import unittest
from automation.reporter import calculate_summary


class TestCalculateSummary(unittest.TestCase):
    def test_all_success(self):
        results = {
            "Python": {"success": True},
            "Git": {"success": True},
            "Docker": {"success": True},
        }
        result = calculate_summary(results)
        expected = {
            "Total": 3,
            "Passed": 3,
            "Failed": 0,
            "Success Rate": 100.0,
        }
        self.assertEqual(result, expected)

    def test_all_failed(self):
        results = {
            "Python": {"success": False},
            "Git": {"success": False},
            "Docker": {"success": False},
        }
        result = calculate_summary(results)
        expected = {
            "Total": 3,
            "Passed": 0,
            "Failed": 3,
            "Success Rate": 0.0,
        }
        self.assertEqual(result, expected)

    def test_mixed_results(self):
        results = {
            "Python": {"success": True},
            "Git": {"success": False},
            "Docker": {"success": True},
        }
        result = calculate_summary(results)
        expected = {
            "Total": 3,
            "Passed": 2,
            "Failed": 1,
            "Success Rate": 66.66666666666666,
        }
        self.assertEqual(result, expected)

    def test_empty_results(self):
        results = {}
        result = calculate_summary(results)
        expected = {
            "Total": 0,
            "Passed": 0,
            "Failed": 0,
            "Success Rate": 0.0,
        }
        self.assertEqual(result, expected)

    def test_fractional_rate(self):
        results = {
            "Python": {"success": True},
            "Git": {"success": False},
            "Docker": {"success": False},
        }
        result = calculate_summary(results)
        expected = {
            "Total": 3,
            "Passed": 1,
            "Failed": 2,
            "Success Rate": 33.33333333333333,
        }
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()