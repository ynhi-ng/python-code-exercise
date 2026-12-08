Task 9 - Full Cypher
Background
All your work so far has been a great help to us. As a culmination of your work with us please combine your previous efforts to make an all in one tool for decrypting text.
Your final script should combine the behaviour of task 7 and task 8. If the user inputs a number as a key decrypt the text using the Caesar Cypher (opens in new tab) of task 7, otherwise apply the Vigenère Cypher (opens in new tab) of task 8.

Description
Implement the functions caesar_cypher, vigenere_cipher, and decrypt_cypher in the scaffold. decrypt_cypher should call caesar_cypher or vigenere_cipher depending on its decryption_key parameter.

Your program should proceed as follows:

When your program starts it should display the text "DECRYPT STRING".

Ask the user for input, an encrypted string.

If the encrypted string is empty, print "Empty encrypted string." and let the program exit without producing more output.

If the users input is not empty (""). 

Ask the user for input, either a Caesar Shift (comprised of all digits [0-9]) or Vigenère key (otherwise) to decrypt the text.

Decrypt each letter in sequence (ignoring spaces), using the appropriate cypher.

Note: - You can assume that the encrypted string consists of capital English letters [A-Z].
- You can assume that the user input for the decryption key will either be a valid Caesar shift or a valid Vigenère key.

Examples
Example 1:

DECRYPT STRING
Input encrypted string: 
Empty encrypted string.

Example 2:

DECRYPT STRING
Input encrypted string: CBD
Input key: 2
The decrypted string is:
A
B
C

Example 3:

DECRYPT STRING
Input encrypted string: PBU VAT
Input key: PASSWORD
The decrypted string is:
A
B
C
D
E
F

