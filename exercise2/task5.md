Task 5 - Sticky Business
Background
Testing our vacuum has revealed something surprising. There are multiple ways for something to be dirty! We've modified our robots to be able to mop in addition to their regular cleaning capabilities.

Description
Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the global variables and functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line if __name__ == "__main__":. It ensures that the code bellow only runs when you use the Run button, and not when you use the Test button.

The global variable cleaning_space is a list of lists representing a two dimensional grid of locations in space the vacuum is deployed in. The origin position (0, 0) in this space is the top left corner, with (9, 9) being the bottom right corner. A location in cleaning_space contains:

None if that location is clean,

"d" if dirt is at that locations,

"l" if water is at that location,

or "m" if mud is at that location.

The global variable obstruction_space is a list of lists representing a two dimensional grid of locations. A location in obstruction_space contains:

None if that location is clear of obstructions,

"r" if a robot vacuum is at that location,

"c" if a cat is at that location,

or "w" if a wall is at that location.

cleaning_space and obstruction_space will have the same number of rows and columns as one another.

def vacuum_action(vacuum, action): receives as input a vacuum list containing the state of a vacuum, and an action string specifying what the vacuum should do. It returns the string of the action the vacuum performed e.g. if action is "forward" but the vacuum would leave the bounds of cleaning_space, "turn-right" is performed and returned instead. The contents of the vacuum list, the cleaning_space locations, and the obstruction_spaces locations should be updated according to action.

The vacuum list has the same contents as in Task 4.

The action string will be one of ["turn-left", "turn-right", "clean", "mop", "forward"]. 

The "clean" action sets the location occupied by the vacuum in cleaning_space to None if dirt ("d") is at that location.

The "mop" action sets the location occupied by the vacuum in cleaning_space to None if water ("l") is at that location.

The "forward" action updates the row and column positions of the vacuum in the direction it is facing. 

Diagonal movement is allowed.

If the vacuum is over a location with dirt ("d") in cleaning_space when it performs the "forward" action, it will move by one location and smear the dirt into the location it ends in after the action. 

If the vacuum ends in a clean (None) location, dirt ("d") is set in its new location.

If the vacuum ends in a water ("l") location, mud ("m") is set in its new location.

If the vacuum is over a location with water ("l") in cleaning_space when it performs the "forward" action, it will slip and move by two locations in its facing direction and smear water into the location it skips over. 

If the vacuum skips over a clean (None) location, water ("l") is set in the location it skipped over.

If the vacuum skips over a dirt ("d") location, mud ("m") is set in the location it skipped over.

If the vacuum skips over a water ("l") location, the location it skipped over is left as water ("l").

The vacuum's new location after it has slipped is left unchanged.

If the vacuum is over a location with mud ("m") in cleaning_space when it performs the "forward" action, it will move by one location and smear the mud into the location it ends in after the action. Mud ("m") is set in its new location.

If the vacuum would leave the bounds of cleaning_space by moving forward, it performs the "turn-right" action instead.

If the vacuum would overlap with a cat ("c") by moving forward (including skipping over one by slipping on water), the cat will move by one location in the direction of the vacuum's facing if the space is clear of obstructions; and the vacuum performs the "turn-right" action instead.

If the vacuum would overlap with a wall ("w") by moving forward (including skipping over one by slipping on water), it performs the "turn-right" action instead.

The remaining actions "turn-left", and "turn-right" behave as in Task 4.

def perform_cleaning(instructions, vacuum, log): receives as input a instructions file path, a vacuum list containing the state of a vacuum, and a log file path. It should open the file named by instructions and have the vacuum execute the action strings on each line one after another. It does not return anything, the contents of the vacuum list, the cleaning_space locations, and the obstruction_space locations should be updated.

Each line of the instructions file is a single string which is a valid argument for vacuum_action's action parameter.

The actions performed by the vacuum should be recorded in the log file as per Task 4.

Note: You can assume that the inputs given to all your functions are of the correct type.

Note: You can assume that all commands contained in the instructions file will be valid commands in lowercase characters.

Examples
Example 1:

test_log = "test_log.txt"
test_commands = "example_commands.txt"
# forward
# forward

vacuum = [3,1,"N"]

# Room State
# ...
# ...
# .l.
# .r.

perform_cleaning(test_commands,vacuum,test_log)
# Command <- forward
# vacuum = [2,1,"N"]
# Room State
# ...
# ...
# .r.
# ...
# Log Contents "test_log.txt"
# forward

# Command <- forward
# vacuum = [0,1,"N"] # Robot moved two locations
# Room State
# .r. # Robot is over a clean location now
# .l. # Water smeared into the location the robot skipped
# .l.
# ...
# Log Contents "test_log.txt"
# forward
# forward # Only one forward movement occoured, even if the robot moved two locations


----
Example 2:

test_log = "test_log.txt"
test_commands = "example_commands.txt"
# forward
# forward

vacuum = [2,1,"N"]

# Room State
# ...
# .l.
# .r.

perform_cleaning(test_commands,vacuum,test_log)
# Command <- forward
# vacuum = [1,1,"N"]
# Room State
# ...
# .r.
# ...
# Log Contents "test_log.txt"
# forward

# Command <- forward
# vacuum = [1,1,"NE"] # Robot turned right instead
# Room State
# ... # There was not two locations for the robot to move forward
# .r.
# ...
# Log Contents "test_log.txt"
# forward
# turn-right


