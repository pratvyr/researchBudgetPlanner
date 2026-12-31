import unittest
from research_budget_planner import *
class T(unittest.TestCase):
 def test_within_token_budget(self): self.assertLessEqual(plan()["tokens_used"],5400)
 def test_within_time(self): self.assertLessEqual(plan()["minutes_used"],90)
 def test_bad_budget(self): self.assertRaises(ValueError,plan,token_budget=0)
 def test_big_budget_needs_approval(self):
  self.assertTrue(plan(token_budget=50000,minute_budget=500)["needs_approval"])
 def test_small_no_approval(self): self.assertFalse(plan()["needs_approval"])
 def test_all_fit_huge_budget(self):
  self.assertEqual(len(plan(token_budget=100000,minute_budget=1000)["chosen"]),len(TASKS))
 def test_tiny_budget_skips(self):
  r=plan(token_budget=100,minute_budget=5); self.assertEqual(r["chosen"],[])
if __name__=="__main__": unittest.main()
