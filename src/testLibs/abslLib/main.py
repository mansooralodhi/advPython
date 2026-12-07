from absl.testing import absltest, parameterized

class TestCases(parameterized.TestCase, absltest.TestCase):
    
    @parameterized.parameters(
            (10, -2, 8),
            (-2, -3, -6),
    )
    def test_add(self, a, b, c):
        self.assertEqual(a+b, c)


if __name__ == '__main__':
    absltest.main()