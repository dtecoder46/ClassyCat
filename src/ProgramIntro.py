"""
Purpose: to print out a stylized version of "ClassyCat"
Parameters: none
Return: none
"""


def title() -> None:
    ascii_file = open("ClassyCatASCII.txt", "r")

    ascii_title: str = ascii_file.read()
    
    print("\n")
    print(f"\033[38;2;153;0;255m{ascii_title}")
    print(f"\033[38;2;255;255;255mWelcome!")

    ascii_file.close()

"""
Purpose: to inform the user on what this program does and what they need to do
Parameters: none
Return: none
"""

def purpose():
    purpose = "\nClassyCat is a program that summarizes input text by finding synonyms. All you need to do is put a paragraph (200 words) of text into input.txt and wait for the results!\n"

    print(purpose)
