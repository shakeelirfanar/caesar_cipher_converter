# Caesar Cipher Converter 🔒

A simple command-line utility written in Python for encrypting and decrypting messages using the classic Caesar Cipher algorithm. This tool allows users to input a message and a numerical shift value to perform the conversion interactively.

***

## Features ✨

* **Encryption and Decryption:** Perform both actions using the same shift logic.
* **Case Handling:** Supports both **uppercase** (A-Z) and **lowercase** (a-z) letters, maintaining the original case.
* **Non-Alphabetic Preservation:** Spaces, numbers, and punctuation are **preserved** (i.e., not encrypted).
* **Continuous Operation:** The program prompts the user to convert multiple messages without needing to restart.

***

## How to Run the Program 🚀

### Prerequisites

You only need Python installed on your system.

*  **Python 3.x**

### Execution

1.  **Save the code:** Save the provided code into a file named `caesar_cipher.py`.
2.  **Open your command line/terminal.**
3.  **Navigate** to the directory where you saved the file.
4.  **Run the script** using the Python interpreter:

    ```bash
    python caesar_cipher.py
    ```

### Interactive Usage

The program will guide you through the conversion process:

1.  **Start:** The program first asks: `Do you want to convert? (y/n)`
2.  **Choice:** Enter `e` for encryption or `d` for decryption.
3.  **Text:** Enter the message you wish to convert (e.g., `Hello World`).
4.  **Shift:** Enter a positive integer for the shift value (e.g., `3`).
5.  **Continue:** After displaying the result, the program asks: `Do you want to convert again? (y/n)`

***

## Code Overview 💡

The core logic is implemented in two functions:

### `ceaser_cipher(text, shift, mode)`

This is the main function responsible for the cryptographic operation.

* It checks the `mode` parameter. If it's **decryption**, it internally reverses the `shift` to a negative value.
* It iterates through each character:
    * If the character is a letter, it converts the character to its **0-25 relative position**, applies the shift using the **modulo 26** operator (`% 26`) to ensure alphabet wrap-around, and converts it back to the corresponding letter.
    * If the character is not a letter, it is appended to the result string unchanged.

### `ask_again(con=False)`

This utility function controls the program's main loop, repeatedly asking the user if they wish to perform another conversion until they enter 'n'.

***

## Example

Assuming a **Shift Value of 3**:

| Action | Input Text | Output Text |
| :---: | :---: | :---: |
| **Encryption** (e) | `Python is fun` | `Sbwrkq lv ixq` |
| **Decryption** (d) | `Sbwrkq lv ixq` | `Python is fun` |
