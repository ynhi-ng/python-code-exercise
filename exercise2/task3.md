ask 3 - Robot Revolution
Background
You are part of a team programming a new generation of robot vacuums. This next generation will be able to receive instructions from a central server which coordinates the cleaning of the space the vacuums are deployed in.

Description
Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the global variables and functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line if __name__ == "__main__":. It ensures that the code bellow only runs when you use the Run button, and not when you use the Test button.

The global variable cleaning_space is a list of lists representing a two dimensional grid of locations in space the vacuum is deployed in. A location in cleaning_space contains True if it is clean or False if it is dirty. The origin position (0, 0) in this space is the top left corner, with (9, 9) being the bottom right corner.

def vacuum_action(vacuum, action): receives as input a vacuum list containing the state of a vacuum, and an action string specifying what the vacuum should do. It does not return anything, the contents of the vacuum list and the cleaning_space locations should be updated according to action.

The vacuum list contains in order: 

The row position of the vacuum in the space,

The column position of the vacuum in the space,

The compass facing of the vacuum from ["N", "NE", "E", "SE", "S", "SW", "W", "NW"].

The action string will be one of ["turn-left", "turn-right", "clean", "forward"]. 

The "turn-left" action updates the facing of the vacuum by one position on the compass. 

A left turn means turning anti-clockwise around the compass positions, e.g. a facing of "SE" is updated to "E" after a left turn.

A facing of "N" is updated to "NW" after a left turn.

The "turn-right" action updates the facing of the vacuum by one position on the compass. 

A right turn means turning clockwise around the compass positions, e.g. a facing of "S" is updated to "SW" after a right turn.

A facing of "NW" is updated to "N" after a right turn.

The "clean" action sets the location occupied by the vacuum in cleaning_space to True.

The "forward" action updates the row and column positions of the vacuum by one location in the direction it is facing. 

Diagonal movement is allowed.

If the vacuum is over a dirty location in cleaning_space when it performs the "forward" action, it will smear the dirt into the location it ends in after the action and set its new location in cleaning_space to False.

If the vacuum would leave the bounds of cleaning_space by moving forward, it performs the "turn-right" action instead.

def perform_cleaning(instructions, vacuum): receives as input a instructions file path, and a vacuum list containing the state of a vacuum (as per vacuum_action). It should open the file named by instructions and have the vacuum execute the action strings on each line one after another. It does not return anything, the contents of the vacuum list and the cleaning_space locations should be updated.

Each line of the instructions file is a single string which is a valid argument for vacuum_action's action parameter.

Note: You can assume that the inputs given to all your functions are of the correct type. You can assume that all commands contained in the instructions file will be valid commands in lowercase characters.

Examples

test_commands = "example_commands.txt"
# forward
# forward
# forward
# forward
# forward
# forward

vacuum = [1,1,"N"]

# Room State
# ...
# .r.
# ...

perform_cleaning(test_commands,vacuum)
# Command <- forward
# vacuum = [0,1,"N"]
# Room State
# .r.
# ...
# ...

# Command <- forward
# vacuum = [0,1,"NE"] # Can't move forward, so turned right
# Room State
# .r.
# ...
# ...

# Command <- forward
# vacuum = [0,1,"E"] # Can't move forward, so turned right
# Room State
# .r.
# ...
# ...

# Command <- forward
# vacuum = [0,2,"E"]
# Room State
# ..r
# ...
# ...

# Command <- forward
# vacuum = [0,2,"SE"] # Can't move forward, so turned right
# Room State
# ..r
# ...
# ...

# Command <- forward
# vacuum = [0,2,"S"] # Can't move forward, so turned right
# Room State
# ..r
# ...
# ...



-----

test_commands = "example_commands.txt"
# forward
# forward
# turn-right
# turn-right
# forward

vacuum = [2,1,"N"]

# Room State
# ...
# .d.
# .r.

perform_cleaning(test_commands,vacuum)
# Command <- forward
# vacuum = [1,1,"N"]
# Room State
# ...
# .r. # The vacuum is over the dirt
# ...

# Command <- forward
# vacuum = [0,1,"N"]
# Room State
# .r. # The vacumm has smeared dirt with it
# .d.
# ...

# Command <- turn-right
# vacuum = [0,1,"NE"]
# Room State
# .r.
# .d.
# ...

# Command <- turn-right
# vacuum = [0,1,"E"]
# Room State
# .r.
# .d.
# ...

# Command <- forward
# vacuum = [0,2,"E"]
# Room State
# .dr # The vacuum is still smearing dirt
# .d.
# ...


-----

test_commands = "example_commands.txt"
# forward
# clean
# forward

vacuum = [2,1,"N"]

# Room State
# ...
# .d.
# .r.

perform_cleaning(test_commands,vacuum)
# Command <- forward
# vacuum = [1,1,"N"]
# Room State
# ...
# .r. # The vacuum is over the dirt
# ...

# Command <- clean
# vacuum = [1,1,"N"]
# Room State
# ...
# .r. # The vacumm has cleared the dirt
# ...

# Command <- forward
# vacuum = [0,1,"N"]
# Room State
# .r. # No dirt smeared
# ... # No dirt left behind
# ...




