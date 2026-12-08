Task 8 - A French Twist
Background
We've been putting this off so far but its finally time to face it. Robbie didn't only use a Caesar Cypher (opens in new tab) when they encrypted the files; for some key files they apparently used a Vigenère Cipher (opens in new tab).
Please modify your script to decrypt using the Vigenère Cipher (opens in new tab).

Description
Your program should proceed as follows:

When your program starts it should display the text "DECRYPT STRING".

Ask the user for input, an encrypted string.

If the encrypted string is empty, print "Empty encrypted string." and let the program exit without producing more output.

If the users input is not empty (""). 

Ask the user for input, a Vigenère key to decrypt the text.

If the users input is empty, print "Invalid vigenère key." and let the program finish without producing more output.

If the users input is not empty (""). 

Decrypt each letter in sequence (ignoring spaces), using the Vigenère Cipher (opens in new tab).

Note: - You can assume that the encrypted string and vigenère key consists of capital English letters [A-Z].

Examples
Example 1:

DECRYPT STRING
Input encrypted string: 
Empty encrypted string.

Example 2:

DECRYPT STRING
Input encrypted string: DFH
Input vigenère key: 
Invalid vigenère key.

Example 3:

DECRYPT STRING
Input encrypted string: DFH
Input vigenère key: DEF
The decrypted string is:
A
B
C

Example 4:

DECRYPT STRING
Input encrypted string: PBU VAT
Input vigenère key: PASSWORD
The decrypted string is:
A
B
C
D
E
F

Example 5:

DECRYPT STRING
Input encrypted string: HRTXO HOETP
Input vigenère key: ANIMAL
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

Vigenère Cypher : https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher

