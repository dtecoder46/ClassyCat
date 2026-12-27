"""
Purpose: to get contents of a file
Parameters: path
Returns: input_text
"""

def text_input(path):

    # Getting text input

    # text_file = open("../test/test1/test1_input.txt", "r") # test 1

    # text_file = open("../test/test2/test2_input.txt", "r") # test 2

    # text_file = open("../test/test3/test3_input.txt", "r") # test 3

    text_file = open(path, "r")
    
    input_text = text_file.read()

    text_file.close()

    return input_text
