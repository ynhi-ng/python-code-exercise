Task 6 - Password Protected
Background
Our legal teams have raised concerns about people abusing this script to steal our confidential data! We have now password protected all files which contain confidential data.

VALID FILENAMES AND DEPARTMENTS:
filea fileb filec filed filea filec
dep1  dep1  dep2  dep2  dep3  dep3
      pass1       pass2

Please modify your previous script to ask for a password when a user tries to access a file with confidential content. The user has three (3) attempts to enter the password for the file, after which they should be returned to the initial prompt.

Description
Your program should proceed as follows:

When your program starts it should display the text "CHECK FILENAMES".

Ask the user to input a department name.

While the department name input is not "quit". 

If the user input a correct department name, ask the user to input a filename.

Once the user inputs a non-empty filename. 

If a password exists for the entered file, ask the user for a password.

While the user has not given the incorrect password. 

If the user has made three (3) password attempts, reset and return to asking for a department.

If no password exists for the entered file or once the user has given the correct password. 

Display to the user if the file name is or is not valid for the given department.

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
Input a department (or quit to exit): dep2
Input a filename: filed
3 password attempts remain.
Input password: notthepassword
2 password attempts remain.
Input password: pass2
filed - is a valid filename for - dep2
Input a department (or quit to exit): quit
GOODBYE

Example 3:

CHECK FILENAMES
Input a department (or quit to exit): dep1
Input a filename: fileb
3 password attempts remain.
Input password: notthepassword
2 password attempts remain.
Input password: 
1 password attempts remain.
Input password: wrongpass
Input a department (or quit to exit): quit
GOODBYE

Example 4:

CHECK FILENAMES
Input a department (or quit to exit): dep1
Input a filename: fileb
3 password attempts remain.
Input password: notthepassword
2 password attempts remain.
Input password: 
1 password attempts remain.
Input password: wrongpass
Input a department (or quit to exit): dep2
Input a filename: filed
3 password attempts remain.
Input password: pass2
filed - is a valid filename for - dep2
Input a department (or quit to exit): quit
GOODBYE