import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_bootoptimizer.core import BootOptimizer

class TestBoot(unittest.TestCase):
    def test_analyze(self):
        b=BootOptimizer()
        r=b.analyze_boot()
        self.assertGreater(r["total_services"],0)
    def test_sequence(self):
        b=BootOptimizer()
        seq=b.optimize_sequence()
        self.assertEqual(seq[0][0],"pineapd")
    def test_savings(self):
        b=BootOptimizer()
        r=b.estimate_savings(["cron","syslog"])
        self.assertEqual(r["disabled"],2)

if __name__=="__main__": unittest.main()
