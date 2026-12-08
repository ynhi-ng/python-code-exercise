Task 7 - Full Cypher
Background
You have already been a great help so far undoing the damage of Robbie's rampage. We're going to bring in more developers to assist you and would like you to get them setup with the Caesar Cypher (opens in new tab) fast so they can begin working as soon as they arrive.

ALPHABET TABLE:
A  B  C  D  E  F  G  H  I  J  K  L  M  N  O  P  Q  R  S  T  U  V  W  X  Y  Z
00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25

Please write a script which will accept a user inputted encrypted string, followed by a user inputted Caesar Shift; your program should decrypt the string. The first letter of the string was encrypted using the Caesar Shift given to you as input, the second letter of the string was encrypted using the first letter of the string, and so on.

Note: - The mathematical formula for decrypting using a Caesar Cypher is: DECRYPTED = (ENCRYPTED - SHIFT) mod 26.

Description
Your program should proceed as follows:

When your program starts it should display the text "DECRYPT STRING".

Ask the user for input, an encrypted string.

If the encrypted string is empty, print "Empty encrypted string." and let the program exit without producing more output.

If the users input is not empty ("").

Ask the user for input, a Caesar Shift (a number from the range [0-25]) to decrypt the first letter.

If the users input is not from the range [0-25], print "Invalid caesar shift." and let the program finish without producing more output.

If the users input is from the range [0-25]. 

Decrypt each letter in sequence (ignoring spaces), using the previous letter as the Caesar Shift to the current letter.

Note: - You can assume that the encrypted string consists of capital English letters [A-Z].

Examples
Example 1:

DECRYPT STRING
Input encrypted string: 
Empty encrypted string.

Example 2:

DECRYPT STRING
Input encrypted string: CBD
Input caesar shift: -3
Invalid caesar shift.

Example 3:

The first letter C gets decrypted to A by the shift of 2. A represents a new shift of 0, the second letter B gets decrypted to B by the shift of 0. B represents a new shift of 1, the third letter D gets decrypted to C by the shift of 1.

DECRYPT STRING
Input encrypted string: CBD
Input caesar shift: 2
The decrypted string is:
A
B
C

Example 4:

DECRYPT STRING
Input encrypted string: DBD FHJ
Input caesar shift: 3
The decrypted string is:
A
B
C
D
E
F

Example 5:

DECRYPT STRING
Input encrypted string: PLPWZ KKFCO
Input caesar shift: 8
The decrypted string is:
H
E
L
L
O
W
O
R
L
D