Task 4 - Unexpected Obstruction
Background
Of course our vacuums must continue working even when the space they are deployed in have obstructions inside the space. The next prototype of the vacuums must take this reality into account.

Description
Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the global variables and functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line if __name__ == "__main__":. It ensures that the code bellow only runs when you use the Run button, and not when you use the Test button.

The global variable cleaning_space is a list of lists representing a two dimensional grid of locations in space the vacuum is deployed in. A location in cleaning_space contains True if it is clean or False if it is dirty. The origin position (0, 0) in this space is the top left corner, with (9, 9) being the bottom right corner.

The global variable obstruction_space is a list of lists representing a two dimensional grid of locations. A location in obstruction_space contains:

None if that location is clear of obstructions,

"r" if a robot vacuum is at that location,

"c" if a cat is at that location,

or "w" if a wall is at that location.

cleaning_space and obstruction_space will have the same number of rows and columns as one another.

def vacuum_action(vacuum, action): receives as input a vacuum list containing the state of a vacuum, and an action string specifying what the vacuum should do. It returns the string of the action the vacuum performed e.g. if action is "forward" but the vacuum would leave the bounds of cleaning_space, "turn-right" is performed and returned instead. The contents of the vacuum list, the cleaning_space locations, and the obstruction_spaces locations should be updated according to action.

The vacuum list has the same contents as in Task 3. 

The action string will be one of ["turn-left", "turn-right", "clean", "forward"].

The "forward" action updates the row and column positions of the vacuum by one location in the direction it is facing. 

Diagonal movement is allowed.

If the vacuum is over a dirty location in cleaning_space when it performs the "forward" action, it will smear the dirt into the location it ends in after the action and set its new location in cleaning_space to False.

If the vacuum would leave the bounds of cleaning_space by moving forward, it performs the "turn-right" action instead.

If the vacuum would overlap with a cat ("c") by moving forward, the cat will move by one location in the direction of the vacuum's facing if the space is clear of obstructions; and the vacuum performs the "turn-right" action instead.

If the vacuum would overlap with a wall ("w") by moving forward, it performs the "turn-right" action instead.

The remaining actions "turn-left", "turn-right", and "clean" behave as in Task 3.

def perform_cleaning(instructions, vacuum, log): receives as input a instructions file path, a vacuum list containing the state of a vacuum, and a log file path. It should open the file named by instructions and have the vacuum execute the action strings on each line one after another. It does not return anything, the contents of the vacuum list, the cleaning_space locations, and the obstruction_space locations should be updated.

Each line of the instructions file is a single string which is a valid argument for vacuum_action's action parameter.

The actions actually performed by the vacuum should be recorded in the log file with one action on each line.

Note: You can assume that the inputs given to all your functions are of the correct type. INFO: You can assume that all commands contained in the instructions file will be valid commands in lowercase characters.

Examples

test_log = "test_log.txt"
test_commands = "example_commands.txt"
# forward

vacuum = [2,1,"N"]

# Room State
# ...
# .w.
# .r.

perform_cleaning(test_commands,vacuum,test_log)
# Command <- forward
# vacuum = [2,1,"NE"] # Robot turned right instead
# Room State
# ...
# .w.
# .r.
# Log Contents "test_log.txt"
# turn-right # The right turn was recorded instead of the forward command


-----

test_log = "test_log.txt"
test_commands = "example_commands.txt"
# forward

vacuum = [2,1,"N"]

# Room State
# ...
# .c.
# .r.

perform_cleaning(test_commands,vacuum,test_log)
# Command <- forward
# vacuum = [2,1,"NE"]
# Room State
# .c. # Cat moved North by one space
# ...
# .r.
# Log Contents "test_log.txt"
# turn-right


-----

test_log = "test_log.txt"
test_commands = "example_commands.txt"
# forward

vacuum = [1,1,"N"]

# Room State
# .c.
# .r.
# ...

perform_cleaning(test_commands,vacuum,test_log)
# Command <- forward
# vacuum = [1,1,"NE"] # Robot still moved right
# Room State
# .c. # Cat did not move because there was nowhere for it to move to the North
# .r.
# ...
# Log Contents "test_log.txt"
# turn-right



