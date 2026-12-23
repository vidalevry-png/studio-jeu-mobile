import ast
import subprocess
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from threading import Barrier

from studio_budget import Blocked, GitLedger, Quote, REF, day_at, reconcile, reserve, reserve_pair, totals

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
        initial = self.store.encode(dict(version=1, entries={}, frozen=False))
        blob = g("hash-object", "-w", "--stdin", data=initial)
        tree = g("mktree", data=f"100644 blob {blob}\tledger.json\n")
        self.anchor = g("commit-tree", tree, "-m", "fixture")
        g("push", "origin", self.anchor + ":" + REF)
        g("update-ref", "refs/surge/verified", self.anchor)

    def writer(self, name):
        directory = self.root / name
        directory.mkdir()
        store = GitLedger(directory)
        store.git("init")
        store.git("config", "user.email", "test@example.invalid")
        store.git("config", "user.name", "Offline")
        store.git("remote", "add", "origin", str(self.remote))
        if hasattr(self, "anchor"):
            store.git("fetch", "origin", REF)
            store.git("update-ref", "refs/surge/verified", self.anchor)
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

    def simulate(self, plan, calls, receipts, clock=today):
        # Offline only. Each fake returns one final amount covering all attempts.
        held = reserve_pair(self.store, "cycle", plan, clock)
        day = plan[0].valid_day
        for provider in ("claude", "openai"):
            key = "cycle:" + provider
            _, state = self.store.read()
            row = state["entries"][key]
            if (day_at(clock) != day or row["actual"] is not None
                    or row["maximum"] != held[provider]):
                raise Blocked()
            calls.append(provider)
            reconcile(self.store, key, lambda k, _: receipts.get(k), clock)
        return held, totals(self.store.read()[1]["entries"], day)

    def test_pair_settles_separately(self):
        calls = []
        held, spent = self.simulate([replace(C, attempts=2), Q], calls,
                                    {"cycle:claude": 420000, "cycle:openai": 310000})
        self.assertEqual(calls, ["claude", "openai"])
        self.assertEqual(held, {"claude": 2000000, "openai": 1000000})
        self.assertEqual(spent, {"claude": 420000, "openai": 310000})

    def test_pair_no_partial_dispatch(self):
        reserve(self.store, "manual", [Q]*5, today)
        head = self.store.read()[0]
        calls = []
        for plan in ([C], [Q], [C, Q]):
            with self.assertRaises(Blocked):
                self.simulate(plan, calls, {})
        self.assertEqual(calls, [])
        self.assertEqual(self.store.read()[0], head)

    def test_pair_lost_receipt_blocks_next_and_replay(self):
        calls = []
        for _ in range(2):
            with self.assertRaises(Blocked):
                self.simulate([C, Q], calls, {})
        self.assertEqual(calls, ["claude"])
        self.assertEqual(totals(self.store.read()[1]["entries"], DAY),
                         {"claude": 1000000, "openai": 1000000})

    def test_pair_unconfirmed_commit(self):
        self.store.commit = lambda *_: None
        calls = []
        with self.assertRaises(Blocked):
            self.simulate([C, Q], calls, {})
        self.assertEqual(calls, [])


class StudioCycle(unittest.TestCase):
    writer = Budget.writer

    def setUp(self):
        Budget.setUp(self)
        self.prepare_cycle()

    def prepare_cycle(self):
        from studio_cycle import Fixture
        self.items = {
            "design": Fixture(C, "Afficher le stock", (100000,)),
            "patch": Fixture(replace(Q, attempts=2),
                             "--- a/index.html\n+++ b/index.html\n@@ -1 +1 @@\n-FREIN\n+FREIN x1\n",
                             (50000, 200000)),
            "review": Fixture(C, "approve", (80000,)),
        }

    def run_cycle(self, qa=lambda patch: True):
        from studio_cycle import rehearse
        return rehearse(self.store, "offline.1", "Stock lisible", self.items, qa, today)

    def test_role_order_retry_and_restart(self):
        def apply_and_check(patch):
            target = self.root / "index.html"
            target.write_text("FREIN\n")
            subprocess.run(["git", "apply", "-"], cwd=self.root, input=patch,
                           check=True, text=True)
            return target.read_text() == "FREIN x1\n"
        result = self.run_cycle(apply_and_check)
        self.assertEqual([x[:2] for x in result["trace"]],
                         [("design", "claude"), ("patch", "openai"),
                          ("qa", True), ("review", "claude")])
        self.assertEqual(result["status"], "director_review")
        self.assertEqual(result["reserved"], {"claude": 2000000, "openai": 2000000})
        spent = totals(self.writer("restart").read()[1]["entries"], DAY)
        self.assertEqual(spent, {"claude": 180000, "openai": 250000})

    def test_no_substitution(self):
        self.items["design"] = self.items["patch"]
        with self.assertRaises(Blocked):
            self.run_cycle()
        self.assertEqual(self.store.read()[1]["entries"], {})

    def test_failed_qa_overrides_approval(self):
        self.assertEqual(self.run_cycle(lambda patch: False)["status"], "revise")

    def test_independent_veto(self):
        self.items["review"] = replace(self.items["review"], result="reject")
        self.assertEqual(self.run_cycle()["status"], "revise")

    def test_review_reserved_up_front(self):
        reserve(self.store, "manual", [C]*4, today)
        with self.assertRaises(Blocked):
            self.run_cycle(lambda _: self.fail("unexpected QA"))
        self.assertNotIn("offline.1:openai", self.store.read()[1]["entries"])

    def test_missing_receipt_keeps_holds(self):
        self.items["review"] = replace(self.items["review"], costs=(None,))
        with self.assertRaises(Blocked):
            self.run_cycle()
        self.assertTrue(all(r["actual"] is None for r in self.store.read()[1]["entries"].values()))

    def test_full_rewrite_stops_before_qa(self):
        self.items["patch"] = replace(self.items["patch"], result="<html></html>")
        with self.assertRaises(Blocked):
            self.run_cycle(lambda _: self.fail("unexpected QA"))


class LedgerRecovery(unittest.TestCase):
    setUp = Budget.setUp
    writer = Budget.writer

    def test_restart_after_remote_rollback(self):
        old = self.store.read()[0]
        reserve(self.store, "manual", [Q]*5, today)
        self.store.git("push", "--force", "origin", old + ":" + REF)
        with self.assertRaises(Blocked):
            reserve(GitLedger(self.store.directory), "auto", [Q], today)

    def test_forward_commit_erasing_spend(self):
        reserve(self.store, "manual", [C]*5, today)
        head, state = self.store.read()
        state["entries"].clear()
        other = self.writer("other")
        other.read()
        other.commit(head, state)
        with self.assertRaises(Blocked):
            self.store.read()

    def test_settled_amount_cannot_be_reduced(self):
        reserve(self.store, "manual", [C], today)
        reconcile(self.store, "manual:claude", lambda *_: 900000, today)
        head, state = self.store.read()
        state["entries"]["manual:claude"]["actual"] = 1
        other = self.writer("other")
        other.read()
        other.commit(head, state)
        with self.assertRaises(Blocked):
            self.store.read()

    def test_new_runner_needs_trusted_reference(self):
        untrusted = self.writer("blank")
        untrusted.git("update-ref", "-d", "refs/surge/verified")
        with self.assertRaises(Blocked):
            untrusted.read()

    def test_settlement_must_be_confirmed(self):
        reserve(self.store, "manual", [C], today)
        self.store.commit = lambda *_: None
        with self.assertRaises(Blocked):
            reconcile(self.store, "manual:claude", lambda *_: 100000, today)
        self.assertEqual(totals(self.store.read()[1]["entries"], DAY)["claude"], 1000000)

    def test_hidden_freeze_blocks_new_reader(self):
        head, state = self.store.read()
        state["frozen"] = True
        self.store.commit(head, state)
        frozen = self.store.git("ls-remote", "origin", REF).split()[0]
        state["frozen"] = False
        self.store.commit(frozen, state)
        with self.assertRaises(Blocked):
            self.writer("restart").read()


class IndependentWitness(unittest.TestCase):
    writer = Budget.writer

    def setUp(self):
        import sqlite3
        from contextlib import closing
        Budget.setUp(self)
        self.db = self.root / "control.db"
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("CREATE TABLE checkpoint(id INTEGER PRIMARY KEY, tip TEXT NOT NULL)")
            db.execute("INSERT INTO checkpoint VALUES(1, ?)", (self.anchor,))
        self.store = self.fresh("first")

    def fresh(self, name):
        from studio_checkpoint import Witness, VerifiedLedger
        # No local checkpoint survives replacement of the worker.
        worker = self.writer(name)
        worker.git("update-ref", "-d", "refs/surge/verified")
        return VerifiedLedger(worker.directory, Witness(self.db))

    def test_new_worker_preserves_settlement(self):
        reserve_pair(self.store, "manual", [C, Q], today)
        reconcile(self.fresh("second"), "manual:claude", lambda *_: 270000, today)
        state = self.fresh("third").read()[1]
        self.assertEqual(totals(state["entries"], DAY), {"claude":270000,"openai":1000000})

    def test_rollback_on_new_worker(self):
        reserve(self.store, "manual", [C]*5, today)
        self.store.git("push", "--force", "origin", self.anchor + ":" + REF)
        with self.assertRaises(Blocked):
            reserve(self.fresh("restart"), "auto", [C], today)

    def test_interruption_between_stores(self):
        def power_loss(*_):
            raise InterruptedError()
        self.store.witness.advance = power_loss
        with self.assertRaises(InterruptedError):
            reserve(self.store, "manual", [C], today)
        with self.assertRaises(Blocked):
            self.fresh("restart").read()

    def test_compare_and_swap(self):
        reserve(self.store, "manual", [Q], today)
        current = self.store.witness.read()
        with self.assertRaises(Blocked):
            self.store.witness.advance(self.anchor, "a"*40)
        self.assertEqual(self.store.witness.read(), current)

    def test_missing_witness_never_bootstraps(self):
        import sqlite3
        self.db.unlink()
        with self.assertRaises(sqlite3.OperationalError):
            self.store.read()
        self.assertFalse(self.db.exists())


class PublicLedger(unittest.TestCase):
    setUp = Budget.setUp
    writer = Budget.writer

    def test_minimal_public_data(self):
        import json
        reserve_pair(self.store, "12345", [C, Q], today)
        head, state = self.store.read()
        self.assertEqual(self.store.git("ls-tree", "--name-only", head), "ledger.json")
        self.assertEqual(json.loads(self.store.git("show", head + ":ledger.json")), state)

    def test_extra_fields_refused_before_push(self):
        reserve(self.store, "12345", [C], today)
        head, state = self.store.read()
        state["entries"]["12345:claude"]["prompt"] = "private"
        with self.assertRaises(Blocked):
            self.store.commit(head, state)
        self.assertEqual(self.store.read()[0], head)


class IntegratedRehearsal(unittest.TestCase):
    setUp = IndependentWitness.setUp
    writer = Budget.writer
    fresh = IndependentWitness.fresh

    def test_paired_cycle_and_restart_near_limit(self):
        from studio_cycle import rehearse
        StudioCycle.prepare_cycle(self)
        reserve(self.store, "earlier", [Q]*3, today)
        report = rehearse(self.store, "trial", "Stock", self.items,
                           lambda patch: "+FREIN x1" in patch, today)
        self.assertEqual(report["status"], "director_review")
        second = self.fresh("next")
        self.assertEqual(totals(second.read()[1]["entries"], DAY),
                         {"claude":180000, "openai":3250000})
        with self.assertRaises(Blocked):
            rehearse(second, "retry", "Stock", self.items,
                      lambda _: self.fail("over-budget retry reached QA"), today)
        self.assertNotIn("retry:claude", second.read()[1]["entries"])


class Pilot(unittest.TestCase):
    setUp = IndependentWitness.setUp
    writer = Budget.writer
    fresh = IndependentWitness.fresh

    def test_ceiling_and_no_second_pilot(self):
        from studio_pilot import simulate_pilot
        report = simulate_pilot(self.store, 1000000, 2000, today)
        self.assertTrue(report["simulated"])
        self.assertEqual(report["reserved"], {"claude":144900, "openai":149040})
        self.assertEqual(report["simulated_cost"], report["reserved"])
        with self.assertRaises(Blocked):
            simulate_pilot(self.fresh("rerun"), 1000000, 2000, today)

    def test_aggregate_both_claude_calls_before_writing(self):
        from studio_pilot import simulate_pilot
        with self.assertRaises(Blocked):
            simulate_pilot(self.store, 4200000, 0, today)
        self.assertEqual(self.store.read()[0], self.anchor)

    def test_openai_alone_over_limit(self):
        from studio_pilot import simulate_pilot
        with self.assertRaises(Blocked):
            simulate_pilot(self.store, 4100000, 0, today)
        self.assertEqual(self.store.read()[0], self.anchor)

    def test_stale_rates_or_missing_tax(self):
        from studio_pilot import estimate_plan
        for day, tax in [("2026-12-24", 2000), (DAY, None)]:
            with self.assertRaises(Blocked):
                estimate_plan(day, 1000000, tax)

    def test_manual_spend_limits_pilot(self):
        from studio_pilot import simulate_pilot
        reserve(self.store, "manual", [C]*5, today)
        with self.assertRaises(Blocked):
            simulate_pilot(self.fresh("next"), 1000000, 2000, today)
        self.assertEqual(len(self.store.read()[1]["entries"]), 1)


class PersistentPilot(unittest.TestCase):
    setUp = Budget.setUp
    writer = Budget.writer

    def open_worker(self, name, protected):
        from studio_budget import open_persistent_ledger
        worker = self.writer(name)
        worker.git("update-ref", "-d", "refs/surge/verified")
        return open_persistent_ledger(worker.directory, self.anchor, protected=protected)

    def test_pilot_survives_fresh_worker_without_sqlite(self):
        from studio_pilot import simulate_pilot
        first = self.open_worker("first", True)
        result = simulate_pilot(first, 1000000, 2000, today)
        second = self.open_worker("second", True)
        self.assertEqual(totals(second.read()[1]["entries"], DAY), result["reserved"])
        with self.assertRaises(Blocked):
            simulate_pilot(second, 1000000, 2000, today)

    def test_unprotected_or_unknown_remote(self):
        for i, status in enumerate([False, None, "true"]):
            with self.assertRaises(Blocked):
                self.open_worker("worker" + str(i), status)
