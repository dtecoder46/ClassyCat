import unittest

class className(unittest.TestCase):
  def test_function(self): # you are required to put test_ at the front
    self.assertEqual(2 + 2, 4)
    """
    List of tests:
    .assertEqual - check if two values are equal
    .assertFalse - check if an expression is false
    .assertTrue - check if an expression is true
    .assertRaises - check if something raises an error
    """
    print('Addition test passed')

suite = unittest.TestLoader().loadTestsFromTestCase(className)
runner = unittest.TextTestRunner(verbosity=0)
result = runner.run(suite)
print(f'Tests run: {result.testsRun}')
