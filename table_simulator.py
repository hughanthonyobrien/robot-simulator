#!/usr/bin/env python3
"""
Table Object Simulator
Simulates an object moving on a table without falling off.
"""

import sys


class Direction:
    """Represents cardinal directions and rotation logic."""
    NORTH, EAST, SOUTH, WEST = 0, 1, 2, 3
    
    @staticmethod
    def rotate_cw(direction):
        return (direction + 1) % 4
    
    @staticmethod
    def rotate_ccw(direction):
        return (direction - 1) % 4


class Table:
    """Represents the table surface."""
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def is_valid_position(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height


class SimulationObject:
    """Represents the moving object."""
    def __init__(self, x, y, direction=Direction.NORTH):
        self.x = x
        self.y = y
        self.direction = direction
    
    def move_forward(self):
        if self.direction == Direction.NORTH:
            return self.x, self.y - 1
        elif self.direction == Direction.EAST:
            return self.x + 1, self.y
        elif self.direction == Direction.SOUTH:
            return self.x, self.y + 1
        else:  # WEST
            return self.x - 1, self.y
    
    def move_backward(self):
        if self.direction == Direction.NORTH:
            return self.x, self.y + 1
        elif self.direction == Direction.EAST:
            return self.x - 1, self.y
        elif self.direction == Direction.SOUTH:
            return self.x, self.y - 1
        else:  # WEST
            return self.x + 1, self.y


class Simulator:
    """Main simulation controller."""
    def __init__(self, table, obj):
        self.table = table
        self.obj = obj
        self.failed = False
    
    def execute_command(self, command):
        if command == 1:  # Move forward
            new_x, new_y = self.obj.move_forward()
            if self.table.is_valid_position(new_x, new_y):
                self.obj.x, self.obj.y = new_x, new_y
            else:
                self.failed = True
        elif command == 2:  # Move backward
            new_x, new_y = self.obj.move_backward()
            if self.table.is_valid_position(new_x, new_y):
                self.obj.x, self.obj.y = new_x, new_y
            else:
                self.failed = True
        elif command == 3:  # Rotate clockwise
            self.obj.direction = Direction.rotate_cw(self.obj.direction)
        elif command == 4:  # Rotate counterclockwise
            self.obj.direction = Direction.rotate_ccw(self.obj.direction)
    
    def run(self, commands):
        for cmd in commands:
            if cmd == 0:  # Quit
                break
            self.execute_command(cmd)
            if self.failed:
                break
        
        if self.failed:
            return -1, -1
        return self.obj.x, self.obj.y


def main():
    # Read input
    lines = sys.stdin.read().strip().split('\n')
    tokens = []
    for line in lines:
        tokens.extend(line.split(','))
    
    # Parse header
    width = int(tokens[0])
    height = int(tokens[1])
    start_x = int(tokens[2])
    start_y = int(tokens[3])
    
    # Parse commands
    commands = [int(tokens[i]) for i in range(4, len(tokens))]
    
    # Create simulation
    table = Table(width, height)
    obj = SimulationObject(start_x, start_y)
    simulator = Simulator(table, obj)
    
    # Run simulation
    final_x, final_y = simulator.run(commands)
    
    # Output result
    print(f"{final_x}, {final_y}")


if __name__ == "__main__":
    main()
