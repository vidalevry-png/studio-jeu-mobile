import json
import unittest
from decimal import Decimal
from studio_metrics import attempt, estimate, measure


class Meter(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(estimate("claude-sonnet-4-6", 51029, 0, 44131, Decimal("1.2")),
                         Decimal("0.9780624"))
        for model in ["unknown", None]:
            self.assertIsNone(estimate(model, 10, 0, 1, Decimal("1")))

    def test_cache_and_reasoning_are_not_double_counted(self):
        payload = dict(model="gpt-5.6-terra", usage=dict(
            input_tokens=10000, input_tokens_details=dict(cached_tokens=2000),
            output_tokens=2000, output_tokens_details=dict(reasoning_tokens=500)))
        records = []
        with attempt("openai", "design", dict(model="gpt-5.6-terra"), records.append) as log:
            log(payload)
        r = json.loads(records[0].split(" ", 1)[1])
        self.assertEqual(r["input_fresh"], 8000)
        self.assertEqual(Decimal(r["scenario_eur"]), Decimal("0.04848"))
        self.assertIsNone(r["verified_eur"])

    def test_claude_separate_usage(self):
        u = dict(input_tokens=42, cache_read_input_tokens=20, cache_creation_input_tokens=4)
        r = measure("claude",dict(usage=u))
        self.assertEqual((r["input_fresh"], r["cache_read"], r["cache_write"]), (42,20,4))
        self.assertIsNone(r["output_total"])

    def test_failure_privacy_and_retry(self):
        rows = []
        for _ in range(2):
            with self.assertRaises(TimeoutError):
                with attempt("openai","vision",dict(model="gpt-5.6-terra", input=[
                        dict(content=[dict(type="input_image", image_url="PRIVATE")])]),rows.append):
                    raise TimeoutError("PRIVATE")
        self.assertNotIn("PRIVATE", str(rows))
        a,b = [json.loads(v.split(" ",1)[1]) for v in rows]
        self.assertNotEqual(a["call"],b["call"])
        self.assertEqual(a["images"],1)
        self.assertIsNone(a["scenario_eur"])

    def test_tools_unpriced(self):
        rows = []
        with attempt("claude","review",dict(model="claude-sonnet-4-6",tools=[{}]),rows.append) as log:
            log(dict(model="claude-sonnet-4-6",usage=dict(input_tokens=10,
                cache_read_input_tokens=0, cache_creation_input_tokens=0, output_tokens=10)))
        self.assertIsNone(json.loads(rows[0].split(" ",1)[1])["scenario_eur"])

    def test_public_log_omits_costs_and_usage(self):
        import io
        from contextlib import redirect_stdout
        output = io.StringIO()
        with redirect_stdout(output):
            with attempt("openai", "design", dict(model="gpt-5.6-terra")) as log:
                log(dict(model="gpt-5.6-terra", usage=dict(input_tokens=13000,
                         input_tokens_details=dict(cached_tokens=0), output_tokens=500)))
        self.assertEqual(output.getvalue(), "SURGE_USAGE completed\n")
