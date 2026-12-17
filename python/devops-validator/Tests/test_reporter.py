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
            "total": 3,
            "passed": 3,
            "failed": 0,
            "success_rate": 100.0,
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
            "total": 3,
            "passed": 0,
            "failed": 3,
            "success_rate": 0.0,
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
            "total": 3,
            "passed": 2,
            "failed": 1,
            "success_rate": 66.66666666666666,
        }
        self.assertEqual(result, expected)

    def test_empty_results(self):
        results = {}
        result = calculate_summary(results)
        expected = {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "success_rate": 0.0,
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
            "total": 3,
            "passed": 1,
            "failed": 2,
            "success_rate": 33.33333333333333,
        }
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()