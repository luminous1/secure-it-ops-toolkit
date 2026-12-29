import unittest
from secure_it_ops.health import system_health
from secure_it_ops.network import check_port
from secure_it_ops.report import incident_report

class TestToolkit(unittest.TestCase):
    def test_health(self):
        h=system_health(); self.assertIn("disk_free_gb",h); self.assertGreaterEqual(h["disk_used_percent"],0)
    def test_closed_port(self):
        self.assertFalse(check_port("127.0.0.1",9,timeout=1))
    def test_report(self):
        self.assertIn("Incident: Test",incident_report("Test","high"))

if __name__=="__main__": unittest.main()
