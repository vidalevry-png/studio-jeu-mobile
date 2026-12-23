import json
import os
import unittest
from unittest.mock import patch
import test_budget as fixture
import studio_live as live
from studio_budget import Blocked, totals


class PilotContract(unittest.TestCase):
    setUp = fixture.Budget.setUp
    writer = fixture.Budget.writer

    def test_receipts_and_replay(self):
        requests = []
        def invoke(stage, prompt):
            requests.append(stage)
            if stage == "patch":
                return json.dumps(["3 FOIS +1 FREIN","STOP","Attends","Tape ici"]), 200, 50
            return "APPROUVE", 100, 50
        args = (self.store, repr(live.LABELS), 1000000, 2000, fixture.today, invoke)
        diff, report = live.pilot(*args)
        self.assertIn("3 FOIS", diff)
        self.assertEqual(totals(self.store.read()[1]["entries"], fixture.DAY),
                         report["estimated_micro_eur"])
        with self.assertRaises(Blocked):
            live.pilot(*args)
        self.assertEqual(requests, ["design","patch","review"])

    def test_no_opening_no_network(self):
        with patch.dict(os.environ, dict(GITHUB_REPOSITORY=live.REPO, GITHUB_RUN_ATTEMPT="1",
                GITHUB_REF="refs/heads/surge/budget/offline-ledger", OPENING=""), clear=True):
            with patch.object(live, "request") as send, self.assertRaises(Blocked):
                live.preflight()
            send.assert_not_called()

    def test_reject_code(self):
        with self.assertRaises(Blocked):
            live.make_patch(repr(live.LABELS), json.dumps(["3 FREIN","<script>","OK","OK"]))

    def test_http_contracts(self):
        def send(host, path, headers, body):
            data = json.loads(body)
            self.assertNotIn("tools", data)
            response = dict(model=data["model"], id="unit", usage=dict(input_tokens=42,output_tokens=2))
            if host == "api.anthropic.com":
                return dict(response,stop_reason="end_turn",content=[dict(type="text",text="OK")])
            self.assertEqual(host,"api.openai.com")
            return dict(response,status="completed",output=[dict(type="message",
                        content=[dict(type="output_text",text="OK")])])
        with patch.dict(os.environ,dict(OPENAI_API_KEY="fixture",ANTHROPIC_API_KEY="fixture"),clear=True):
            for stage in ["design","patch","review"]:
                self.assertEqual(live.call(stage,"test",send), ("OK",42,2))
