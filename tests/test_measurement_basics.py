import unittest
import json
import subprocess
import sys
from examples.measurement_basics import probabilities, sample


class MeasurementTests(unittest.TestCase):
    def test_known_states(self):
        self.assertEqual(probabilities([]), {'0':1.0,'1':0.0})
        self.assertEqual(probabilities(['X']), {'0':0.0,'1':1.0})
        self.assertAlmostEqual(probabilities(['H'])['0'], .5)
        self.assertAlmostEqual(probabilities(['H','H'])['0'], 1)
        self.assertAlmostEqual(probabilities(['H','Z','H'])['1'], 1)

    def test_samples(self):
        first=sample(['H'],1000,42)
        self.assertEqual(first,sample(['H'],1000,42))
        self.assertEqual(sum(first['counts'].values()),1000)
        self.assertTrue(400 < first['counts']['0'] < 600)

    def test_invalid_input(self):
        with self.assertRaises(ValueError): probabilities(['BAD'])
        for n in [0,100001,1.5,True]:
            with self.assertRaises(ValueError): sample(['H'],n)

    def test_cli_default(self):
        result=subprocess.run([sys.executable, 'examples/measurement_basics.py', '--shots', '5'],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['shots'], 5)
