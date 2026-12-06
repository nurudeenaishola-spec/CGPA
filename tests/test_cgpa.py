import os
import tempfile
import unittest

import CGPA


class TestCGPA(unittest.TestCase):
    def test_five_point_grading_and_decimals(self):
        self.assertEqual(CGPA.get_grade_and_point(70, 5.0), ("A", 5))
        self.assertEqual(CGPA.get_grade_and_point(69.5, 5.0), ("B", 4))
        self.assertEqual(CGPA.get_grade_and_point(59.9, 5.0), ("C", 3))
        self.assertEqual(CGPA.get_grade_and_point(49.5, 5.0), ("D", 2))
        self.assertEqual(CGPA.get_grade_and_point(44.5, 5.0), ("E", 1))
        self.assertEqual(CGPA.get_grade_and_point(39.9, 5.0), ("F", 0))

    def test_four_point_grading_and_degree_class(self):
        self.assertEqual(CGPA.get_grade_and_point(75, 4.0), ("A", 4))
        self.assertEqual(CGPA.get_grade_and_point(64.5, 4.0), ("B", 3))
        self.assertEqual(CGPA.get_grade_and_point(42, 4.0), ("F", 0))
        self.assertEqual(CGPA.get_degree_class(3.65, 4.0), "First Class Honours")
        self.assertEqual(CGPA.get_degree_class(4.50, 5.0), "First Class Honours")

    def test_target_cgpa_predictor(self):
        # Current: 40 units, 160 points (4.00 CGPA). Next: 20 units, target 4.30 -> need 4.90
        achievable = CGPA.predict_required_gpa(40, 160, 20, 4.30, max_scale=5.0)
        self.assertTrue(achievable["achievable"])
        self.assertAlmostEqual(achievable["required_gpa"], 4.90, places=2)

        # Already secured
        secured = CGPA.predict_required_gpa(40, 196, 10, 3.50, max_scale=5.0)
        self.assertTrue(secured["achievable"])
        self.assertEqual(secured["required_gpa"], 0.0)

        # Impossible target (> 5.0)
        impossible = CGPA.predict_required_gpa(40, 120, 10, 4.80, max_scale=5.0)
        self.assertFalse(impossible["achievable"])

    def test_save_to_file_sanitizes_name_and_history_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = CGPA.save_to_file("Sample Report", "../Nurudeen/Ishola!!", output_dir=tmpdir)
            self.assertIsNotNone(path)
            self.assertEqual(os.path.basename(path), "Nurudeen_Ishola_CGPA_Result.txt")
            self.assertTrue(os.path.exists(path))

            hist_path = os.path.join(tmpdir, "history.json")
            CGPA.save_history({"gpa": 4.5, "cgpa": 4.5}, history_file=hist_path)
            loaded = CGPA.load_history(history_file=hist_path)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["cgpa"], 4.5)


if __name__ == "__main__":
    unittest.main()
