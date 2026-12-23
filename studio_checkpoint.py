"""Offline recovery adapter. A trusted operator provisions the independent DB.
No automatic bootstrap, reconciliation of divergent stores or network setup.
SQLite here models a durable witness on one host, not GitHub runner storage.
"""
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from studio_budget import GitLedger, PIN, REF, require


class Witness:
    def __init__(self, path):
        self.uri = Path(path).resolve().as_uri() + "?mode=rw"

    def read(self):
        with closing(sqlite3.connect(self.uri, uri=True)) as db:
            rows = db.execute("SELECT id, tip FROM checkpoint").fetchmany(2)
            require(len(rows) == 1 and rows[0][0] == 1)
            tip = rows[0][1]
            require(type(tip) is str and re.fullmatch("[0-9a-f]{40}", tip))
            return tip

    def advance(self, old, new):
        require(re.fullmatch("[0-9a-f]{40}", new) and new != old)
        with closing(sqlite3.connect(self.uri, uri=True)) as db:
            db.execute("PRAGMA synchronous=FULL")
            with db:
                changed = db.execute("UPDATE checkpoint SET tip=? WHERE id=1 AND tip=?",
                                     (new, old))
                require(changed.rowcount == 1)


class VerifiedLedger(GitLedger):
    def __init__(self, directory, witness, key):
        super().__init__(directory, key)
        self.witness = witness

    def read(self):
        expected = self.witness.read()
        # A new checkout may seed its local pin only from the independent store.
        if not self.git("for-each-ref", "--format=%(refname)", PIN):
            self.git("fetch", "--no-tags", "origin", REF)
            require(self.git("rev-parse", "FETCH_HEAD") == expected)
            self.git("update-ref", PIN, expected, "0" * 40)
        head, state = super().read()
        require(head == expected == self.witness.read())
        return head, state

    def commit(self, parent, state):
        require(self.witness.read() == parent)
        oid = super().commit(parent, state)
        # A crash in this gap leaves the two stores inconsistent. All readers
        # refuse new work until an operator verifies and repairs the mismatch.
        self.witness.advance(parent, oid)
        require(self.witness.read() == oid)
        return oid
