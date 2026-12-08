Task 1 - Simple Cypher
Background
Robbie told us they used a Caesar Cipher (opens in new tab) to encrypt some filenames using the English alphabet of 26 letters:

ALPHABET TABLE:
A  B  C  D  E  F  G  H  I  J  K  L  M  N  O  P  Q  R  S  T  U  V  W  X  Y  Z
00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25

For example, with a shift of 3, the letter A is encrypted by the letter D. With the same shift, decrypting D yields A.

Write a program that decrypts one letter represented by a number as shown in ALPHABET TABLE, given a shift. It should read from the user a first number representing a letter, and a second number to shift the first number by. Your program should then output the result. You will need to decide on appropriate variable names for the inputs your program receives and results of calculations your program performs.

Description
Your program should proceed as follows:

When your program starts, it should display the text "CAESAR CYPHER DECRYPT".

Ask the user for input, an encrypted letter (a number from the range [0-25]).

Ask the user for input, the Caesar Shift used to decrypt the letter (a number from the range [0-25]).

Calculate and decrypted letter (as a number from the range [0-25]) and display it to the user.

Note: - The mathematical formula for decrypting using a Caesar Cypher (opens in new tab) is: DECRYPTED = (ENCRYPTED - SHIFT) mod 26.
- You can assume all inputs are non-negative integers from the range [0-25] inclusive.

Examples
Example 1: Encrypted letter is D, number 03 from ALPHABET TABLE.

CAESAR CYPHER DECRYPT
Input a number from ALPHABET TABLE: 3
Input a caesar shift: 3

The decrypted entry in ALPHABET TABLE is: 0

Example 2: Encrypted letter is U, number 20 from ALPHABET TABLE.

CAESAR CYPHER DECRYPT
Input a number from ALPHABET TABLE: 20
Input a caesar shift: 8

The decrypted entry in ALPHABET TABLE is: 12

Example 3: Encrypted letter is H, number 07 from ALPHABET TABLE.

CAESAR CYPHER DECRYPT
Input a number from ALPHABET TABLE: 7
Input a caesar shift: 18

The decrypted entry in ALPHABET TABLE is: 15

Caesar Cypher :https://en.wikipedia.org/wiki/Caesar_cipher

