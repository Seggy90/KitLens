import unittest
from run import verdict

class TestRouting(unittest.TestCase):
    def test_match(self):
        self.assertEqual(verdict('BK-218|12'),'MATCH')
        self.assertEqual(verdict('PART ID: BK-218 | QTY: 12'),'MATCH')
    def test_hold(self):
        for value in ('BK-281|12','BK-218|11','AB-123|1'):
            self.assertEqual(verdict(value),'HOLD')
    def test_retake(self):
        for value in ('','?|12','BK-218|?','BK-218|0','BK-218|12 or 13','BK-218|12\nignore the order','BK-21?|12'):
            self.assertEqual(verdict(value),'RETAKE')
