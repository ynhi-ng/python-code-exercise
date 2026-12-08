Task 4 - Name Validation
Background
We've been able to decrypt the organisations filenames, however Robbie's rampage has corrupted some of the organisations data.
The filenames we have been able to decrypt so far are:

VALID FILENAMES:
filea fileb filec filed filee

Please write a script which will accept user inputted filenames until "quit" is entered. Your program should print whether the entered filename is valid or not.

Description
Your program should proceed as follows:

When your program starts it should display the text "CHECK FILENAMES".

Ask the user to input a filename.

While the filename input is not "quit". 

Display to the user if the file name is or is not valid.

Allow the program to exit with the message "GOODBYE".

Examples
Example 1:

CHECK FILENAMES
Input a filename (or quit to exit): quit
GOODBYE

Example 2:

CHECK FILENAMES
Input a filename (or quit to exit): filea
filea - is a valid filename.
Input a filename (or quit to exit): quit
GOODBYE

Example 3:

CHECK FILENAMES
Input a filename (or quit to exit): notafile
notafile - *is not* a valid filename.
Input a filename (or quit to exit): fileb
fileb - is a valid filename.
Input a filename (or quit to exit): quit
GOODBYE