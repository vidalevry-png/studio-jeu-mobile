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

    def test_rerun_no_network(self):
        with patch.dict(os.environ, dict(GITHUB_REPOSITORY=live.REPO, GITHUB_RUN_ATTEMPT="2",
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

    def test_only_known_history(self):
        rows = [dict(id=i, status="completed", run_attempt=1, path=".github/workflows/"+path)
                for i,path in [(51269949166,"studio.yml"),(51319568111,"surge-pilot.yml"),(51320529748,"surge-pilot.yml"),(51321602143,"surge-pilot.yml"),(51322711211,"surge-pilot.yml"),(51325952261,"surge-pilot.yml"),(51329965360,"surge-pilot.yml")]]
        live.check_history(dict(total_count=7, workflow_runs=rows), 9)
        rows[0]["run_attempt"] = 2
        with self.assertRaises(Blocked):
            live.check_history(dict(total_count=7, workflow_runs=rows), 9)

    def test_retry_preserves_first_holds_and_refuses_replay(self):
        plan, held = live.estimate_plan(fixture.DAY, 1000000, 2000)
        live.reserve_pair(self.store, "reserve28", [fixture.C,fixture.Q]*4, fixture.today)
        live.reserve_pair(self.store, live.FIRST_ID, list(plan.values()), fixture.today)
        prior, state = self.store.read()
        def fresh(name):
            worker = self.writer(name)
            worker.git("update-ref","-d",live.PIN)
            return live.resume_once(worker.directory, fixture.DAY, prior)
        store = fresh("retry")
        def stop(*_):
            raise TimeoutError()
        with self.assertRaises(TimeoutError):
            live.pilot(store, repr(live.LABELS), 1000000, 2000, fixture.today, stop)
        rows = store.read()[1]["entries"]
        for key,row in state["entries"].items():
            self.assertEqual(rows[key],row)
        for provider in held:
            self.assertEqual(rows[live.PILOT_ID+":"+provider]["maximum"], held[provider])
        with self.assertRaises(Blocked):
            fresh("duplicate")


class DiagnosticTests(unittest.TestCase):
    def test_rate_limit_has_provider_and_status_no_body_or_key(self):
        from contextlib import redirect_stdout
        import io
        out = io.StringIO()
        with patch.object(live.http.client, "HTTPSConnection") as factory:
            response = factory.return_value.getresponse.return_value
            response.status = 429
            response.read.return_value = b"private body"
            with redirect_stdout(out), self.assertRaises(Blocked), live.trace("patch", "openai"):
                live.request("api.openai.com", "/v1/responses", {"Authorization":"private key"}, b"private prompt")
            response.read.assert_not_called()
        self.assertIn('"http_status":429', out.getvalue())
        self.assertIn('"step":"patch","provider":"openai","status":"failed"', out.getvalue())
        self.assertNotIn("private", out.getvalue())

    def test_timeout_does_not_log_error_message(self):
        import io
        from contextlib import redirect_stdout
        out = io.StringIO()
        with redirect_stdout(out), self.assertRaises(TimeoutError), live.trace("review","claude"):
            raise TimeoutError("sensitive upstream message")
        self.assertIn('"error":"TimeoutError"', out.getvalue())
        self.assertNotIn("sensitive", out.getvalue())

    def test_label_length_without_contents(self):
        import io
        from contextlib import redirect_stdout
        out = io.StringIO()
        with redirect_stdout(out), self.assertRaises(Blocked):
            live.make_patch(repr(live.LABELS),json.dumps(["3 FREIN","STOP","OK","private"*20]))
        self.assertIn("label_3_length", out.getvalue())
        self.assertNotIn("private", out.getvalue())

    def test_fenced_json_and_non_cascading_changes(self):
        data = json.dumps(["3 FREIN","Tape dans cette zone","OK","Tape ici"])
        diff = live.make_patch(repr(live.LABELS), "```json\n"+data+"\n```")
        self.assertIn("'3 FREIN', 'Tape dans cette zone', 'OK', 'Tape ici'",diff)
        with self.assertRaises(json.JSONDecodeError):
            live.make_patch(repr(live.LABELS), data + " extra")


class ReviewRecovery(unittest.TestCase):
    setUp = fixture.Budget.setUp
    writer = fixture.Budget.writer

    def test_exact_verdict_and_formatting(self):
        for label in ["APPROUVE", "✅ **Approuvé**\nLisible", "## Verdict : APPROUVE",
                      "  approuve\u0301  "]:
            self.assertEqual(live.review_status(label), "director_review")
        for label in ["**REFUSE**", "❌ Refusé\nTrop long."]:
            self.assertEqual(live.review_status(label), "revise")

    def test_no_guessing(self):
        for label in ["", "APPROUVE ou REFUSE", "APPROUVE PAS", "NON APPROUVÉ",
                      "APPROUVE\nVerdict : REFUSE", "APPROUVER", "Sans avis", "❌ APPROUVE", "✅ REFUSE"]:
            self.assertEqual(live.review_status(label), "manual_review")

    def run_review(self, verdict):
        def invoke(stage, prompt):
            if stage == "patch":
                return json.dumps(["3 FOIS +1 FREIN","STOP","Attends","Tape ici"]), 200, 50
            if stage == "design":
                return "Conseil", 100, 50
            self.assertTrue((self.root / "candidate.diff").exists())
            if verdict is None:
                raise TimeoutError()
            return verdict, 100, 50
        return live.pilot(self.store, repr(live.LABELS), 1000000, 2000, fixture.today,
                          invoke, directory=self.root)

    def test_unknown_verdict_keeps_work_and_accounts_usage(self):
        diff, report = self.run_review("À discuter")
        self.assertEqual(report["status"], "manual_review")
        self.assertEqual(report["review"], "À discuter")
        self.assertEqual(len(report["usage"]), 3)
        self.assertEqual((self.root / "candidate.diff").read_text(), diff)
        self.assertEqual(json.loads((self.root / "review.json").read_text()), report)
        self.assertEqual(totals(self.store.read()[1]["entries"], fixture.DAY),
                         report["estimated_micro_eur"])

    def test_review_timeout_keeps_patch_and_holds(self):
        with self.assertRaises(TimeoutError):
            self.run_review(None)
        report = json.loads((self.root / "review.json").read_text())
        self.assertEqual(report["status"], "review_pending")
        self.assertFalse(report["settled"])
        self.assertEqual(len(report["usage"]), 2)
        self.assertIn("3 FOIS", (self.root / "candidate.diff").read_text())
        self.assertTrue(all(r["actual"] is None for r in self.store.read()[1]["entries"].values()))


class SingleCall(unittest.TestCase):
    setUp = fixture.Budget.setUp
    writer = fixture.Budget.writer

    def test_patch_only_no_replay(self):
        plan, _ = live.estimate_plan(fixture.DAY, 1000000, 2000)
        for key in (live.FIRST_ID,live.PILOT_ID):
            live.reserve_pair(self.store,key,list(plan.values()),fixture.today)
        calls = []
        def invoke(stage, prompt):
            calls.append(stage)
            return json.dumps(["3 FOIS +1 FREIN","STOP","Attends","Tape ici"]),200,50
        args = (self.store,repr(live.LABELS),1000000,2000,self.root,fixture.today,invoke)
        live.recover_patch(*args)
        with self.assertRaises(Blocked):
            live.recover_patch(*args)
        self.assertEqual(calls,["patch"])
        self.assertTrue((self.root/"candidate.diff").exists())
        self.assertTrue(json.loads((self.root/"review.json").read_text())["settled"])


class IncompleteClaude(unittest.TestCase):
    def respond(self, stage, stop, text):
        from studio_pilot import BONUS_STEPS
        def send(host,path,headers,body):
            return dict(model=live.RATES["claude"][0], id="unit", stop_reason=stop,
                        usage=dict(input_tokens=42,output_tokens=10),
                        content=[dict(type="text",text=text)])
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY":"fixture"}, clear=True):
            return live.call(stage, "test", send, steps=BONUS_STEPS)

    def test_only_complete_advice(self):
        self.assertEqual(self.respond("design","max_tokens","Conseil complet.\nSuite coupée"),
                         ("Conseil complet.",42,10))

    def test_unsafe_stops(self):
        for stage,stop,text in [("review","max_tokens","APPROUVE\nOui."),
                                ("design","max_tokens","Phrase coupée"),
                                ("design","refusal","Non.")]:
            with self.assertRaises(Blocked):
                self.respond(stage,stop,text)

    def test_bounded_retry(self):
        from studio_pilot import BONUS_STEPS, estimate_plan
        plan, amounts = estimate_plan(fixture.DAY,1000000,2000,BONUS_STEPS)
        self.assertEqual(amounts, {"claude":64170, "openai":42504})
