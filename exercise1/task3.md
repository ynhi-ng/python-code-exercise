Task 3 - Other Alphabets
Background
Thank you for the work you have done so far. It's already helping a lot with the recovery efforts. Apparently Robbie didn't always use the full English alphabet when encrypting the filenames. What this means is that the alphabet table we need to use during decryption isn't always 26 letters.
Please modify your previous script to accept as input the size of the alphabet used for decryption.

Description
Your program should proceed as follows:

When your program starts, it should display the text "CAESAR CYPHER DECRYPT".

Ask the user for input, the size of the alphabet (alphabet_size) to use during decryption (a number from the range [1-26]).

Ask the user for input, an encrypted letter (a number from the range [0-(alphabet_size - 1)]).

Ask the user for input, the Caesar shift used to decrypt the letter (a number from the range [0-(alphabet_size - 1)]).

Calculate the three possible letters (as a number from the range [0-(alphabet_size - 1)]) centered around the Caesar shift and display them it to the user.

Note: - You can assume all inputs non-negative integers from the requested range.

Examples
Example 1:

CAESAR CYPHER DECRYPT
Input size of the alphabet: 10
Input a number from ALPHABET TABLE: 3
Input a caesar shift: 2

The decrypted entries in ALPHABET TABLE are: 9 1 3

Example 2:

CAESAR CYPHER DECRYPT
Input size of the alphabet: 21
Input a number from ALPHABET TABLE: 20
Input a caesar shift: 8

The decrypted entries in ALPHABET TABLE are: 10 12 14

Example 3:

CAESAR CYPHER DECRYPT
Input size of the alphabet: 21
Input a number from ALPHABET TABLE: 7
Input a caesar shift: 18

The decrypted entries in ALPHABET TABLE are: 8 10 12