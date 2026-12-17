import unittest
from main import format_wa
class T(unittest.TestCase):
    def test_format(self): self.assertEqual(format_wa("0858-5095-6913")[0],"6285850956913")
if __name__=="__main__": unittest.main()
