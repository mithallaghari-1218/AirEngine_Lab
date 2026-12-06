import math
import unittest

from data.experimental_data import (
    PRESSURES_BAR, LOADS_KG, RPM_MATRIX, lookup_rpm,
    get_long_dataframe, get_wide_dataframe,
)
from calculations.engine_performance import (
    calculate_torque_according_to_thesis,
    calculate_power_w,
    calculate_worked_example,
)


class ResearchDataTests(unittest.TestCase):
    def test_dataset_dimensions(self):
        self.assertEqual(len(PRESSURES_BAR), 5)
        self.assertEqual(len(LOADS_KG), 6)
        self.assertTrue(all(len(row) == 6 for row in RPM_MATRIX.values()))

    def test_known_rpm_lookup(self):
        self.assertEqual(lookup_rpm(7, 0.0), 732)
        self.assertEqual(lookup_rpm(3, 2.5), 472)

    def test_invalid_pressure_is_rejected(self):
        with self.assertRaises(ValueError):
            lookup_rpm(8, 0.0)

    def test_invalid_load_is_rejected(self):
        with self.assertRaises(ValueError):
            lookup_rpm(5, 0.75)

    def test_thesis_formula_example(self):
        torque = calculate_torque_according_to_thesis(2.5, 0.5, 0.14, 0.20)
        power = calculate_power_w(torque, 623)
        self.assertAlmostEqual(torque, 3.332, places=3)
        self.assertAlmostEqual(power, 217.381, places=2)

    def test_power_with_pi_314(self):
        torque = calculate_torque_according_to_thesis(2.5, 0.5, 0.14, 0.20)
        self.assertAlmostEqual(calculate_power_w(torque, 623, pi_value=3.14), 217.271, places=2)

    def test_worked_example_keys(self):
        result = calculate_worked_example()
        self.assertEqual(set(result), {"torque_nm", "power_w", "speed_rpm"})


class CalculationValidationTests(unittest.TestCase):
    def test_negative_inputs_rejected(self):
        with self.assertRaises(ValueError):
            calculate_torque_according_to_thesis(-1, 0, 0.14, 0.2)
        with self.assertRaises(ValueError):
            calculate_power_w(-1, 600)
        with self.assertRaises(ValueError):
            calculate_power_w(1, -600)

    def test_dead_load_must_not_be_below_spring_balance(self):
        with self.assertRaises(ValueError):
            calculate_torque_according_to_thesis(0.5, 2.5, 0.14, 0.2)

    def test_invalid_pi_rejected(self):
        with self.assertRaises(ValueError):
            calculate_power_w(1, 600, pi_value=0)


class DataFrameTests(unittest.TestCase):
    def test_long_dataframe_has_30_rows_and_columns(self):
        df = get_long_dataframe()
        self.assertEqual(len(df), 30)
        self.assertEqual(
            list(df.columns),
            ["Pressure (bar)", "Load (kg)", "Speed (rpm)", "Data type"],
        )

    def test_wide_dataframe_shape(self):
        df = get_wide_dataframe()
        self.assertEqual(df.shape, (5, 7))
        self.assertEqual(df.columns[0], "Pressure (bar)")

    def test_rpm_increases_with_pressure_at_every_load(self):
        pressures = sorted(RPM_MATRIX)
        for i in range(len(LOADS_KG)):
            values = [RPM_MATRIX[p][i] for p in pressures]
            self.assertEqual(values, sorted(values))

    def test_rpm_decreases_with_load_at_every_pressure(self):
        for readings in RPM_MATRIX.values():
            self.assertEqual(readings, sorted(readings, reverse=True))

    def test_extremes_and_average_drop(self):
        all_values = [v for row in RPM_MATRIX.values() for v in row]
        self.assertEqual(max(all_values), 732)
        self.assertEqual(min(all_values), 472)
        drops = [r[i] - r[i + 1] for r in RPM_MATRIX.values() for i in range(5)]
        self.assertTrue(math.isclose(sum(drops) / len(drops), 26.24, abs_tol=0.01))


if __name__ == "__main__":
    unittest.main()
