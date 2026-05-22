import importlib.util
import pathlib
import unittest


METRICS_PATH = (
    pathlib.Path(__file__).resolve().parents[1] / "gsm-infinite" / "metrics.py"
)
spec = importlib.util.spec_from_file_location("metrics", METRICS_PATH)
metrics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metrics)


class CalculateAucTest(unittest.TestCase):
    def test_auc_starts_from_op_two(self):
        auc = metrics.calculate_auc([1, 2, 3], [1.0, 0.5, 0.5])

        self.assertEqual(auc, 50)

    def test_auc_truncates_when_accuracy_drops_below_threshold(self):
        auc = metrics.calculate_auc([2, 3, 4], [0.9, 0.04, 1.0])

        self.assertEqual(auc, 90)

    def test_auc_uses_actual_operation_stride(self):
        auc = metrics.calculate_auc([2, 5, 9], [0.5, 0.25, 0.25])

        self.assertEqual(auc, 250)

    def test_auc_sorts_points_before_integrating(self):
        auc = metrics.calculate_auc([5, 2, 9], [0.25, 0.5, 0.25])

        self.assertEqual(auc, 250)


if __name__ == "__main__":
    unittest.main()
