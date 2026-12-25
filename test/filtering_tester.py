import unittest

class testClass(unittest.TestCase):
    def test_function(self):
        self.assertEqual(2 + 2, 4)
        print('Addition test passed')

    
    def test_filter(self):
        
        expf = open("test1/test1_expected.txt", "r")
        outputf = open("output.txt", "r")

        exp_txt = expf.read().rstrip()
        output_txt = outputf.read()

        expf.close()
        outputf.close()

        self.assertEqual(output_txt, exp_txt)

        print("Filtering test passed")

suite = unittest.TestLoader().loadTestsFromTestCase(testClass)
runner = unittest.TextTestRunner(verbosity=0)
result = runner.run(suite)
print(f'Tests run: {result.testsRun}')

"""
List of tests:
.assertEqual - check if two values are equal
.assertFalse - check if an expression is false
.assertTrue - check if an expression is true
.assertRaises - check if something raises an error
"""
