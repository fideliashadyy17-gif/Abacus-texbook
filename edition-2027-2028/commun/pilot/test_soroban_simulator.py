#!/usr/bin/env python3
"""Focused regression tests for the deterministic review simulator."""
from __future__ import annotations

import unittest

from soroban_simulator import simulate_multiplication, validate_simulation


class SorobanSimulatorTests(unittest.TestCase):
    def test_integer_product_has_no_decimal_shift(self):
        simulation = simulate_multiplication("12", "2", "multi_digit_multiplication")
        self.assertEqual(simulation["expected"], "24")
        self.assertEqual(simulation["final_state"]["kind"], "final")
        self.assertIn("No decimal shift", simulation["final_state"]["label"])
        self.assertEqual(validate_simulation(simulation)["status"], "PASS")

    def test_zero_multiplier_keeps_a_valid_zero_state(self):
        simulation = simulate_multiplication("1.2", "0", "decimal_multiplication")
        self.assertEqual(simulation["expected"], "0.0")
        self.assertEqual(simulation["addition_steps"], [])
        self.assertEqual(simulation["final_state"]["digits"], [0, 0, 0, 0, 0])
        self.assertEqual(validate_simulation(simulation)["status"], "PASS")

    def test_every_rod_has_one_upper_and_four_lower_beads(self):
        simulation = simulate_multiplication("1.25", "4", "decimal_multiplication")
        for state in [*simulation["states"], *simulation["column_states"]]:
            for rod in state["rods"]:
                self.assertEqual(rod["upper_beads"], 1)
                self.assertEqual(rod["lower_beads"], 4)
                self.assertIn(rod["digit"], range(10))

    def test_carry_with_unchanged_result_is_fully_audited(self):
        # In the second 99 + 99 column, old=9, addend=9, incoming carry=1,
        # total=19, result=9, outgoing carry=1.  The net digit is unchanged,
        # but the legal clear/rebuild actions and column audit must still exist.
        simulation = simulate_multiplication("9.9", "2", "decimal_multiplication")
        matching = [
            column for column in simulation["column_states"]
            if column["addition_step"] == 2
            and column["before_digit"] == 9
            and column["add_digit"] == 9
            and column["incoming_carry"] == 1
            and column["column_total"] == 19
            and column["result_digit"] == 9
            and column["carry"] == 1
        ]
        self.assertEqual(len(matching), 1)
        column = matching[0]
        self.assertGreater(column["action_end"], column["action_start"])
        self.assertEqual(validate_simulation(simulation)["status"], "PASS")

    def test_decimal_shift_does_not_move_beads(self):
        simulation = simulate_multiplication("1.2", "0.5", "decimal_multiplication")
        self.assertEqual(simulation["states"][-2]["digits"], simulation["final_state"]["digits"])
        self.assertNotEqual(simulation["states"][-2]["decimal_index"], simulation["final_state"]["decimal_index"])
        self.assertEqual(simulation["expected"], "0.60")
        self.assertEqual(validate_simulation(simulation)["status"], "PASS")


if __name__ == "__main__":
    unittest.main(verbosity=2)
