import json
import unittest
from unittest.mock import patch
import test_budget as t
import studio_bonus as b
from studio_budget import Blocked, reserve, totals
from studio_pilot import BONUS_STEPS, estimate_plan


class Retry(unittest.TestCase):
    setUp = t.Budget.setUp
    writer = t.Budget.writer

    def test_retains_unknown_costs_and_skips_duplicate_design(self):
        for run, plan in [('v4.2.bonus.1',estimate_plan(t.DAY,1000000,2000)[0]),
                          ('v4.2.bonus.2',estimate_plan(t.DAY,1000000,2000,BONUS_STEPS)[0])]:
            reserve(self.store,run,list(plan.values()),t.today)
        calls=[]
        def fake(stage,prompt):
            calls.append(stage)
            if stage=='patch':
                return json.dumps({k:['effet','charge','geste','conseil'] for k in b.KEYS}),500,2400
            return "APPROUVE",450,100
        with patch.object(b,'OUT',self.root/'out'),patch.object(b,'render',return_value='new'):
            b.cycle(self.store,'old',1000000,2000,t.today,fake)
            with self.assertRaises(Blocked):
                b.cycle(self.store,'old',1000000,2000,t.today,fake)
        self.assertEqual(calls,['patch','review'])
        entries=self.store.read()[1]['entries']
        self.assertIsNone(entries['v4.2.bonus.1:claude']['actual'])
        self.assertIsNone(entries['v4.2.bonus.2:openai']['actual'])
        self.assertEqual(entries['v4.2.bonus.1:openai']['actual'],0)
        self.assertEqual(entries['v4.2.bonus.2:claude']['actual'],3486)
        self.assertEqual(estimate_plan(t.DAY,1000000,2000,b.BONUS_STEPS)[1],
                         {'claude':56304,'openai':115920})
