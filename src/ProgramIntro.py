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
