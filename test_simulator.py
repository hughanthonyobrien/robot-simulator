#!/usr/bin/env 
"""Unit tests for the table simulator."""

import unittest
from io import StringIO
import sys
from table_simulator import Direction, Table, SimulationObject, Simulator


class TestDirection(unittest.TestCase):
    def test_rotate_clockwise(self):
        self.assertEqual(Direction.rotate_cw(Direction.NORTH), Direction.EAST)
        self.assertEqual(Direction.rotate_cw(Direction.EAST), Direction.SOUTH)
        self.assertEqual(Direction.rotate_cw(Direction.SOUTH), Direction.WEST)
        self.assertEqual(Direction.rotate_cw(Direction.WEST), Direction.NORTH)
    
    def test_rotate_counterclockwise(self):
        self.assertEqual(Direction.rotate_ccw(Direction.NORTH), Direction.WEST)
        self.assertEqual(Direction.rotate_ccw(Direction.WEST), Direction.SOUTH)
        self.assertEqual(Direction.rotate_ccw(Direction.SOUTH), Direction.EAST)
        self.assertEqual(Direction.rotate_ccw(Direction.EAST), Direction.NORTH)


class TestTable(unittest.TestCase):
    def test_valid_positions(self):
        table = Table(4, 4)
        self.assertTrue(table.is_valid_position(0, 0))
        self.assertTrue(table.is_valid_position(3, 3))
        self.assertTrue(table.is_valid_position(2, 2))
    
    def test_invalid_positions(self):
        table = Table(4, 4)
        self.assertFalse(table.is_valid_position(-1, 0))
        self.assertFalse(table.is_valid_position(0, -1))
        self.assertFalse(table.is_valid_position(4, 0))
        self.assertFalse(table.is_valid_position(0, 4))


class TestSimulationObject(unittest.TestCase):
    def test_move_forward_north(self):
        obj = SimulationObject(2, 2, Direction.NORTH)
        x, y = obj.move_forward()
        self.assertEqual((x, y), (2, 1))
    
    def test_move_forward_east(self):
        obj = SimulationObject(2, 2, Direction.EAST)
        x, y = obj.move_forward()
        self.assertEqual((x, y), (3, 2))
    
    def test_move_backward_north(self):
        obj = SimulationObject(2, 2, Direction.NORTH)
        x, y = obj.move_backward()
        self.assertEqual((x, y), (2, 3))


class TestSimulator(unittest.TestCase):
    def test_example_case(self):
        """Test the example from the PDF: 4,4,2,2,1,4,1,3,2,3,2,4,1,0"""
        table = Table(4, 4)
        obj = SimulationObject(2, 2)
        simulator = Simulator(table, obj)
        commands = [1, 4, 1, 3, 2, 3, 2, 4, 1, 0]
        final_x, final_y = simulator.run(commands)
        self.assertEqual((final_x, final_y), (0, 1))
    
    def test_fall_off_table(self):
        """Test object falling off table"""
        table = Table(4, 4)
        obj = SimulationObject(0, 0)
        simulator = Simulator(table, obj)
        commands = [1, 0]  # Move north from top edge
        final_x, final_y = simulator.run(commands)
        self.assertEqual((final_x, final_y), (-1, -1))
    
    def test_rotation_commands(self):
        """Test rotation commands"""
        table = Table(4, 4)
        obj = SimulationObject(2, 2)
        simulator = Simulator(table, obj)
        commands = [3, 1, 0]  # Rotate CW (now facing east), move forward
        simulator.run(commands)
        self.assertEqual((obj.x, obj.y), (3, 2))
    
    def test_backward_movement(self):
        """Test backward movement"""
        table = Table(4, 4)
        obj = SimulationObject(2, 2)
        simulator = Simulator(table, obj)
        commands = [2, 0]  # Move backward (south when facing north)
        simulator.run(commands)
        self.assertEqual((obj.x, obj.y), (2, 3))


if __name__ == '__main__':
    unittest.main()
