# Created and owned by Shoukhin.
import unittest
from tool import audit,stamp
NOW="2026-01-01T00:00:00Z"
def c(i,a,b):return {"id":i,"not_before":a,"not_after":b}
class Tests(unittest.TestCase):
    def test_states(self):
        rows=[c("a","2025-01-01T00:00:00Z","2026-03-01T00:00:00Z"),c("b","2025-01-01T00:00:00Z","2026-01-05T00:00:00Z"),c("c","2025-01-01T00:00:00Z","2025-12-01T00:00:00Z"),c("d","2026-02-01T00:00:00Z","2026-03-01T00:00:00Z")]
        x=audit(NOW,30,rows)
        self.assertEqual(x["counts"],dict(valid=1,expiring=1,expired=1,not_yet_valid=1))
        self.assertFalse(x["healthy"])
    def test_offset(self):
        self.assertEqual(stamp(NOW),stamp("2026-01-01T06:00:00+06:00"))
    def test_exact_expiry(self):
        x=audit(NOW,0,[c("x","2025-01-01T00:00:00Z",NOW)])
        self.assertEqual(x["certificates"][0]["state"],"expiring")
    def test_exact_start(self):
        x=audit(NOW,0,[c("x",NOW,"2026-01-02T00:00:00Z")])
        self.assertTrue(x["healthy"])
    def test_fraction(self):
        x=audit(NOW,0,[c("x","2025-01-01T00:00:00Z","2026-01-01T00:00:00.500Z")])
        self.assertEqual(x["certificates"][0]["seconds_until_expiry"],.5)
    def test_empty(self):
        self.assertTrue(audit(NOW,30,[])["healthy"])
    def test_invalid(self):
        for v in ("2026-01-01","2026-01-01T00:00:00","invalid"):
            with self.assertRaises(ValueError):stamp(v)
        with self.assertRaises(ValueError):audit(NOW,True,[])
        with self.assertRaises(ValueError):audit(NOW,30,[c("x",NOW,NOW)])
        with self.assertRaises(ValueError):audit(NOW,30,[c("x",NOW,"2026-02-01T00:00:00Z")]*2)
