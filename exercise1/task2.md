Task 2 - Off by Two
Background
Some filenames are still a little garbled even after we decrypted them with your previous script. Robbie has since admitted that their memory is still a little hazy, and maybe the Caesar shifts they remember are a little off.
Please modify your previous script to also print the entries two (2) to the left and right of what the inputted shift asks for.

Description
Your program should proceed as follows:

When your program starts, it should display the text "CAESAR CYPHER DECRYPT".

Ask the user for input, an encrypted letter (a number from the range [0-25]).

Ask the user for input, the Caesar shift used to decrypt the letter (a number from the range [0-25]).

Calculate the three possible letters (as a number from the range [0-25]) centred around the Caesar shift and display them to the user, from left to right.

Note: - You can assume all inputs are non-negative integers from the range [0-25] inclusive.

Examples
Example 1: Encrypted letter is D, number 03 from ALPHABET TABLE.

CAESAR CYPHER DECRYPT
Input a number from ALPHABET TABLE: 3
Input a caesar shift: 2

The decrypted entries in ALPHABET TABLE are: 25 1 3

Example 2: Encrypted letter is U, number 20 from ALPHABET TABLE.

CAESAR CYPHER DECRYPT
Input a number from ALPHABET TABLE: 20
Input a caesar shift: 8

The decrypted entries in ALPHABET TABLE are: 10 12 14

Example 3: Encrypted letter is H, number 07 from ALPHABET TABLE.

CAESAR CYPHER DECRYPT
Input a number from ALPHABET TABLE: 7
Input a caesar shift: 18

The decrypted entries in ALPHABET TABLE are: 13 15 17