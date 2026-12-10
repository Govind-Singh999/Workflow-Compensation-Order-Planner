import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from main import run

class ProjectTests(unittest.TestCase):
    def test_case_01(self):
        actual=run({'tasks': [{'id': 'a', 'depends_on': [], 'compensatable': True}, {'id': 'b', 'depends_on': ['a'], 'compensatable': True}], 'completed': ['a', 'b']})
        for key,value in {'compensation_order': ['b', 'a']}.items():
            self.assertEqual(actual[key],value)
    def test_case_02(self):
        actual=run({'tasks': [{'id': 'a', 'depends_on': [], 'compensatable': True}, {'id': 'b', 'depends_on': ['a'], 'compensatable': False}], 'completed': ['a', 'b']})
        for key,value in {'blocked': ['a', 'b'], 'compensation_order': []}.items():
            self.assertEqual(actual[key],value)
    def test_case_03(self):
        actual=run({'tasks': [{'id': 'a', 'depends_on': [], 'compensatable': True}, {'id': 'b', 'depends_on': ['a'], 'compensatable': True}, {'id': 'c', 'depends_on': ['b'], 'compensatable': False}], 'completed': ['a', 'b', 'c']})
        for key,value in {'blocked': ['a', 'b', 'c']}.items():
            self.assertEqual(actual[key],value)
    def test_case_04(self):
        actual=run({'tasks': [{'id': 'a', 'depends_on': [], 'compensatable': True}], 'completed': []})
        for key,value in {'complete_plan': True}.items():
            self.assertEqual(actual[key],value)
    def test_case_05(self):
        with self.assertRaises(ValueError):
            run({'tasks': [{'id': 'a', 'depends_on': ['b'], 'compensatable': True}, {'id': 'b', 'depends_on': ['a'], 'compensatable': True}], 'completed': []})
    def test_case_06(self):
        with self.assertRaises(ValueError):
            run({'tasks': [{'id': 'a', 'depends_on': [], 'compensatable': True}, {'id': 'b', 'depends_on': ['a'], 'compensatable': True}], 'completed': ['b']})
    def test_case_07(self):
        with self.assertRaises(ValueError):
            run({'tasks': [{'id': 'a', 'depends_on': ['x'], 'compensatable': True}], 'completed': []})
    def test_cli_example(self):
        result=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True,timeout=15)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout),json.loads(Path('examples/output.json').read_text()))

    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as d:
            bad=Path(d)/'invalid.json'; bad.write_text('{')
            result=subprocess.run([sys.executable,'main.py',str(bad)],capture_output=True,text=True,timeout=15)
            self.assertEqual(result.returncode,2)
            self.assertIn('Invalid input',result.stderr)
