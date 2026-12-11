# Created and owned by Shoukhin.
import unittest
from tool import audit

A={"os":"linux","version":"3.10"}
B={"os":"windows","version":"3.10"}
C={"os":"linux","version":"3.13"}

def obs(a,status="success"):return {"axes":a,"status":status}
def run(required,observations):return audit({"required":required,"observations":observations})

class Tests(unittest.TestCase):
    def test_complete(self):
        self.assertTrue(run([A,B],[obs(A),obs(B)])["passed"])
    def test_missing(self):
        x=run([A,B],[obs(A)])
        self.assertFalse(x["passed"]);self.assertEqual(x["rows"][1]["status"],"missing")
    def test_unsuccessful(self):
        for state in ("failure","running","queued","cancelled","skipped"):
            self.assertFalse(run([A],[obs(A,state)])["passed"])
    def test_duplicate(self):
        x=run([A],[obs(A),obs(A)])
        self.assertEqual(x["rows"][0]["status"],"duplicate")
        self.assertFalse(x["passed"])
    def test_unexpected(self):
        x=run([A],[obs(A),obs(C)])
        self.assertEqual(x["unexpected"][0]["axes"],C)
        self.assertFalse(x["passed"])
    def test_order_independent(self):
        x=run([A,B],[obs(A),obs(B,"failure"),obs(B)])
        self.assertEqual(x,run([B,A],[obs(B),obs(A),obs(B,"failure")]))
    def test_normalized_axis_order(self):
        self.assertTrue(run([A],[obs(dict(reversed(list(A.items()))))])["passed"])
    def test_invalid(self):
        for required,observations in (([],[]),([A,A],[]),([{}],[]),([{"x":True}],[]),([A],[obs(A,"unknown")]),([A],[{"axes":A,"status":[]}])):
            with self.assertRaises(ValueError):run(required,observations)
