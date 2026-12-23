import ast
import subprocess
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from threading import Barrier

from studio_budget import Blocked, GitLedger, Quote, REF, reconcile, reserve, totals

DAY = "2026-12-23"
Q = Quote("openai", "fake", 500000, 500000, 0, 0, 0, 1, 1000000, 0, DAY)
C = replace(Q, provider="claude")


def today():
    return datetime.fromisoformat("2026-12-22T23:01:00+00:00")


class Budget(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.remote = self.root / "remote.git"
        GitLedger(self.root).git("init", "--bare", str(self.remote))
        self.store = self.writer("a")
        g = self.store.git
        blob = g("hash-object", "-w", "--stdin",
                 data='{"version":1,"entries":{},"frozen":false}')
        tree = g("mktree", data=f"100644 blob {blob}\tledger.json\n")
        g("push", "origin", g("commit-tree", tree, "-m", "fixture") + ":" + REF)

    def writer(self, name):
        directory = self.root / name
        directory.mkdir()
        store = GitLedger(directory)
        store.git("init")
        store.git("config", "user.email", "test@example.invalid")
        store.git("config", "user.name", "Offline")
        store.git("remote", "add", "origin", str(self.remote))
        return store

    def test_isolation_and_atomicity(self):
        reserve(self.store, "manual.1", [Q]*5, today)
        other = self.writer("b")
        with self.assertRaises(Blocked):
            reserve(other, "retry.2", [C, Q], today)
        reserve(other, "retry.2", [C]*5, today)
        self.assertEqual(len(self.store.read()[1]["entries"]), 2)

    def test_full_quote(self):
        q = replace(Q, images=200000, tools=300000, other=100000,
                    attempts=2, eur_per_usd_ppm=1100000, tax_bps=2000)
        self.assertEqual(q.maximum(DAY), 4224000)
        with self.assertRaises(Blocked):
            reserve(self.store, "automatic", [q, replace(Q, model="fallback")], today)
        self.assertEqual(replace(Q, input_cost=1, output_cost=1, attempts=3,
                                 eur_per_usd_ppm=100001).maximum(DAY), 3)

    def test_bad_values_and_stale_price(self):
        for bad in [None, -1, True, 0.1]:
            with self.assertRaises(Blocked):
                reserve(self.store, "bad", [replace(Q, tools=bad)], today)
        with self.assertRaises(Blocked):
            reserve(self.store, "bad", [replace(Q, valid_day="2026-12-22")], today)

    def test_unknown_receipt_and_replay(self):
        reserve(self.store, "1.1", [C]*5, today)
        with self.assertRaises(Blocked):
            reconcile(self.store, "1.1:claude", lambda *_: None, today)
        with self.assertRaises(Blocked):
            reserve(self.store, "1.2", [C], today)
        reconcile(self.store, "1.1:claude", lambda *_: 4000000, today)
        with self.assertRaises(Blocked):
            reserve(self.store, "1.1", [C], today)
        reserve(self.store, "1.2", [C], today)
        with self.assertRaises(Blocked):
            reconcile(self.store, "1.1:claude", lambda *_: 0, today)

    def test_midnight_and_summer_time(self):
        reserve(self.store, "old", [C,Q], today)
        reconcile(self.store, "old:openai", lambda *_: 700000, today)
        self.assertEqual(totals(self.store.read()[1]["entries"], "2026-12-24"),
                         {"claude":1000000, "openai":0})
        reserve(self.store, "summer", [replace(Q, valid_day="2027-07-02")],
                lambda: datetime.fromisoformat("2027-07-01T22:00:00+00:00"))

    def test_concurrent_writers(self):
        other = self.writer("b")
        barrier = Barrier(2, timeout=10)
        def race(store):
            commit = store.commit
            def delayed(*args):
                barrier.wait()
                commit(*args)
            store.commit = delayed
            try:
                reserve(store, "same", [Q]*4, today)
                return True
            except subprocess.CalledProcessError:
                return False
        with ThreadPoolExecutor(2) as pool:
            self.assertEqual(sum(pool.map(race, [self.store, other])), 1)

    def test_overrun(self):
        reserve(self.store, "test", [Q], today)
        with self.assertRaises(Blocked):
            reconcile(self.store, "test:openai", lambda *_: 1000001, today)
        with self.assertRaises(Blocked):
            reserve(self.store, "next", [C], today)

    def test_missing_ledger(self):
        self.store.git("remote", "set-url", "origin", str(self.root / "missing"))
        with self.assertRaises(subprocess.CalledProcessError):
            reserve(self.store, "test", [Q], today)

    def test_no_paid_entrypoint(self):
        result = subprocess.run(["python", "-S", "studio.py"], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Studio paid calls disabled", result.stderr)
        checked = 0
        for path in ["studio.py", "openai_director.py"]:
            lines = Path(path).read_text().splitlines()
            for node in ast.walk(ast.parse("\n".join(lines))):
                if isinstance(node, ast.Call) and ast.unparse(node.func).endswith(
                        (".messages.stream", ".responses.create")):
                    self.assertEqual(lines[node.lineno-2].strip(), "require_live_budget()")
                    checked += 1
        self.assertEqual(checked, 3)
