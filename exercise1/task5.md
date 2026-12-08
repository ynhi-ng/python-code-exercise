Task 5 - Department Business
Background
Work is continuing to repair the damage of Robbie's rampage. We are continuing to decrypt filenames but have run into a problem of multiple files having the same name but being part of different departments.

VALID FILENAMES AND DEPARTMENTS:
filea fileb filec filea filec
dep1  dep1  dep2  dep3  dep3

Please modify your previous script to also include a prompt for a department. Your script should only consider a file valid if the department has a file with the inputted name.

Description
Your program should proceed as follows:

When your program starts it should display the text "CHECK FILENAMES".

Ask the user to input a department name or "quit".

While the department name input is not "quit".

If the user input a correct department name, ask the user to input a filename.

Once the user inputs a non-empty filename.

Display to the user if the file name is or is not valid for the given department.

Ask the user to input a department name or "quit".

Allow the program to exit with the message "GOODBYE".

Examples
Example 1:

CHECK FILENAMES
Input a department (or quit to exit): dep1
Input a filename: filea
filea - is a valid filename for - dep1
Input a department (or quit to exit): quit
GOODBYE

Example 2:

CHECK FILENAMES
Input a department (or quit to exit): notadepartment
Input a department (or quit to exit): dep2
Input a filename: filea
filea - *is not* a valid filename for - dep2
Input a department (or quit to exit): quit
GOODBYE

Example 3:

CHECK FILENAMES
Input a department (or quit to exit): dep3
Input a filename: 
Input a filename: filec
filec - is a valid filename for - dep3
Input a department (or quit to exit): quit
GOODBYE

Example 4:

CHECK FILENAMES
Input a department (or quit to exit): dep3
Input a filename: 
Input a filename: filec
filec - is a valid filename for - dep3
Input a department (or quit to exit): dep1
Input a filename: filea
filea - is a valid filename for - dep1
Input a department (or quit to exit): quit
GOODBYE