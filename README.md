# Table Object Simulator

A command-line program that simulates an object moving on a table without falling off.

## Requirements

- Python 3.6+

## Installation

No dependencies required. Just clone the repository.

## Usage

Run the simulator by piping input to stdin:

```bash
echo "4,4,2,2,1,4,1,3,2,3,2,4,1,0" | python table_simulator.py
```

Or from a file:

```bash
python table_simulator.py < input.txt
```

### Input Format

The input consists of comma-separated integers:
1. Table width
2. Table height  
3. Starting X position
4. Starting Y position
5. Command sequence (0-4)

### Commands

- `0` = Quit simulation and print results
- `1` = Move forward one step
- `2` = Move backwards one step
- `3` = Rotate clockwise 90 degrees
- `4` = Rotate counterclockwise 90 degrees

### Output Format

- Success: `x, y` (final position)
- Failure: `-1, -1` (object fell off table)

## Example

Input: `4,4,2,2,1,4,1,3,2,3,2,4,1,0`

Output: `0, 1`

This creates a 4x4 table with the object starting at position [2,2], executes the commands, and outputs the final position.

## Testing

Run the unit tests:

```bash
python test_simulator.py
```

Run with verbose output:

```bash
python test_simulator.py -v
```

Run with coverage (requires `coverage` package):

```bash
pip install coverage
coverage run -m unittest test_simulator.py
coverage report
```

## Design Decisions

### Architecture

The solution uses a simple object-oriented design with clear separation of concerns:

- **Direction**: Handles direction logic and rotations
- **Table**: Validates positions on the table surface
- **SimulationObject**: Represents the moving object with position and direction
- **Simulator**: Orchestrates the simulation execution

### Assumptions

- Origin (0,0) is at the top-left corner
- North means decreasing Y coordinate
- Input is well-formed comma-separated integers
- The object always starts facing north
- Commands after a fall or quit (0) are ignored

### Extensibility

The design allows for easy extensions:

- **Different table shapes**: Subclass `Table` and override `is_valid_position()`
- **New commands**: Add methods to `Simulator.execute_command()` or create a command pattern
- **Protocol changes**: Modify the `main()` function input/output parsing
- **Additional object properties**: Extend `SimulationObject` class

## Code Coverage

The unit tests cover:
- Direction rotation logic (clockwise and counterclockwise)
- Table boundary validation
- Object movement in all directions
- Complete simulation workflow including the provided example
- Edge cases (falling off table, rotations, backward movement)

Coverage gaps:
- Main function stdin/stdout handling (requires integration tests)
- Invalid command values (specification doesn't define behavior)
