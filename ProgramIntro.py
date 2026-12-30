"""
Purpose: to print out a stylized version of "ClassyCat"
Parameters: none
Return: none
"""

def title():
    ascii_file = open("ClassyCatASCII.txt", "r")

    ascii_title = ascii_file.read()

    print(ascii_title)

    ascii_file.close()
