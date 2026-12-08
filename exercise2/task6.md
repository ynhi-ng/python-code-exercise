Task 6 - Scrub a' Dub Dub
Background
We're finally at the stage where we can have multiple robot vacuums working in the same space. But now that there are multiple robots and the server is sending commands to them all at once the way we send them commands has gotten more complicated.

Description
Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the global variables and functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line if __name__ == "__main__":. It ensures that the code bellow only runs when you use the Run button, and not when you use the Test button.

The global variable cleaning_space is a list of lists representing a two dimensional grid of locations in space the vacuum is deployed in. The origin position (0, 0) in this space is the top left corner, with (9, 9) being the bottom right corner. A location in cleaning_space contains:

None if that location is clean,

"d" if dirt is at that locations,

"l" if water is at that location,

"m" if mud is at that location,

or "s" if soap is at that location.

The global variable obstruction_space is a list of lists representing a two dimensional grid of locations. A location in obstruction_space contains:

None if that location is clear of obstructions,

"r" if a robot vacuum is at that location,

"c" if a cat is at that location,

or "w" if a wall is at that location.

cleaning_space and obstruction_space will have the same number of rows and columns as one another.

def vacuum_action(vacuum, action): receives as input a vacuum list containing the state of a vacuum, and an action string specifying what the vacuum should do. It returns the string of the action the vacuum performed e.g. if action is "forward" but the vacuum would leave the bounds of cleaning_space, "turn-right" is performed and returned instead. The contents of the vacuum list, the cleaning_space locations, and the obstruction_spaces locations should be updated according to action.

The vacuum list has the same contents as in Task 5.

The action string will be one of ["turn-left", "turn-right", "clean", "mop", "forward"]. 

The "forward" action updates the row and column positions of the vacuum in the direction it is facing. 

Diagonal movement is allowed.

If the vacuum is over a location with dirt ("d") in cleaning_space when it performs the "forward" action, it will move by one location and smear the dirt into the location it ends in after the action. 

If the vacuum ends in a clean (None) location, dirt ("d") is set in its new location.

If the vacuum ends in a water ("l") location, mud ("m") is set in its new location.

If the vacuum ends in a soap ("s") location, None is set in its new location.

If the vacuum is over a location with water ("l") in cleaning_space when it performs the "forward" action, it will slip and move by two locations in its facing direction and smear water into the location it skips over. 

If the vacuum skips over a clean (None) location, water ("l") is set in the location it skipped over.

If the vacuum skips over a dirt ("d") location, mud ("m") is set in the location it skipped over.

If the vacuum skips over a water ("l") location, the location it skipped over is left as water ("l").

If the vacuum skips over a soap ("s") location, None is set in the location it skipped over.

The vacuum's new location after it has slipped is left unchanged.

If the vacuum is over a location with soap ("s") in cleaning_space when it performs the "forward" action, it will slip and move by two locations and set the location it skips over to clean (None).

If the vacuum is over a location with mud ("m") in cleaning_space when it performs the "forward" action, it will move by one location and smear the mud into the location it ends in after the action. Mud ("m") is set in its new location.

If the vacuum would leave the bounds of cleaning_space by moving forward, it performs the "turn-right" action instead.

If the vacuum would overlap with a cat ("c") by moving forward (including skipping over one by slipping on water/soap), the cat will move by one location in the direction of the vacuum's facing if the space is clear of obstructions; and the vacuum performs the "turn-right" action instead.

If the vacuum would overlap with a wall ("w") by moving forward (including skipping over one by slipping on water/soap), it performs the "turn-right" action instead.

If the vacuum would overlap with a robot vacuum ("r") by moving forward (including skipping over one by slipping on water/soap), it performs the "turn-left" action instead.

The remaining actions "turn-left", "turn-right", "clean", and "mop" behave as in Task 5.

def perform_cleaning(instructions, vacuums, logs): receives as input a instructions file path, a vacuums list containing the states of several vacuums, and a logs list containing one file path per vacuum. It should open the file named by instructions and have each vacuum execute the action strings destined for it one after the another. It does not return anything, the contents of the vacuums list items, the cleaning_space locations, and the obstruction_space locations should be updated.

Each line of the instructions file follows the pattern <robot-index> <action>,<action>...: 

<robot-index> will be an integer which is a valid index into the vacuums list of the vacuum to perform the actions on that line.

Each <action> string will be a valid argument for vacuum_action's action parameter and should be executed in order.

The same <robot-index> can appear on multiple lines in the instructions file.

All the <action> strings on a single line must be completed before the <action> strings on a following line are allowed to begin. e.g. in test_commands.txt:

0 forward,clean,turn-right,turn-right,turn-right
1 forward,clean,turn-right,turn-right,turn-right,turn-right,forward

 Are the first two lines. Robot 0 must complete all of its actions on the first line before Robot 1 begins any of the actions on the second line.

There will be as many file paths in logs as there are vacuum states in vacuums. The actions performed by each vacuum should be recorded in their corresponding log file, with one action per line as in Task 5.

Note: You can assume that the inputs given to all your functions are of the correct type. INFO: You can assume that all commands contained in the instructions file will be valid commands in lowercase characters.

Examples
Example 1:
test_logs = ["test_log1.txt","test_log2.txt"]
test_commands = "example_commands.txt"
# 0 forward,forward
# 1 forward

vacuums = [
        [2,1,"N"],
        [1,1,"N"]
    ]

# Room State
# ...
# .r.
# .r.

perform_cleaning(test_commands,vacuums,test_logs)
# Active Robot <- 0
# Command <- forward
# vacuums = [
#         [2,1,"NW"], # Robot turned left instead
#         [1,1,"N"]
#     ]
# Room State
# ...
# .r. # Robot 1 blocked the movement of robot 0
# .r.
# Log Contents "test_log1.txt"
# turn-left

# Active Robot <- 0
# Command <- forward
# vacuums = [
#         [1,0,"NW"],
#         [1,1,"N"]
#     ]
# Room State
# ...
# rr.
# ...
# Log Contents "test_log1.txt"
# turn-left
# forward

# Active Robot <- 1
# Command <- forward
# vacuums = [
#         [1,0,"NW"],
#         [0,1,"N"]
#     ]
# Room State
# .r.
# r..
# ...
# Log Contents "test_log1.txt"
# turn-left
# forward
# Log Contents "test_log2.txt"
# forward


----


