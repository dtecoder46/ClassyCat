import time # for benchmarking

"""
Purpose: to get contents of a text file
Parameters: none
Returns: input_text
"""

def text_input():

    # Getting text input

    # text_file = open("../test/test1/test1_input.txt", "r") # test 1

    # text_file = open("../test/test2/test2_input.txt", "r") # test 2

    text_file = open("../test/test3/test3_input.txt", "r") # test 3

    input_text = text_file.read()

    text_file.close()

    return input_text


"""
Purpose: to turn input text into words
Parameters: input_text
Returns: no_newlines_wlist
"""
def split_text(input_text):

    # Text to individual words

    ## Assumption: all words are separated by spaces

    word_list = input_text.split(" ")

    """

    To deal with newline characters, we must 
    transfer words into a new list
    and split on any newline characters

    """
    no_newlines_wlist = []

    for word in word_list:
    
        if word.find("\n\n") != -1:
            split_wordnn = word.split("\n\n")
        
            no_newlines_wlist.append(split_wordnn[0])
            no_newlines_wlist.append(split_wordnn[1])

        elif word.find("\n") != -1:
            split_wordn = word.split("\n")

            no_newlines_wlist.append(split_wordn[0])
            no_newlines_wlist.append(split_wordn[1])
    
        else:
            no_newlines_wlist.append(word)

    return no_newlines_wlist

"""
Purpose: to remove unnecessary characters and irrelevant filler words
Parameters: word
Returns: clean_word
"""

def filter(word):

    strings_to_replace = [
            "a", 
            "an", 
            "or", 
            "and", 
            "not", 
            "as", 
            "it", 
            "the", 
            "is", 
            "that", 
            "there", 
            "at", 
            "has"
    ]

    chars_to_replace = [
            ".",
            ",",
            "?",
            "!",
            "\"",
            "-",
            "\'s",
            "\'"
    ]
    
    for char in chars_to_replace:
        word = word.replace(char, "")

    for string in strings_to_replace:
        if word == string:
            word = word.replace(string, "") 

    return word

"""
Purpose: to remove unnecessary characters and irrelevant filler words
Parameters: words
Returns: clean_words
"""

def filter_fillers(words):

    clean_words = []

    for word in words:

        clean_word = filter(word.lower())

        if clean_word == "":
            continue
        else:
            clean_words.append(clean_word)

    print(clean_words)

    # testing

    outfile = open("../test/output.txt", "a")

    outstr = ""

    for word in clean_words:
        outstr += word + " "
    
    print(outstr)

    outstr = outstr.rstrip()

    outfile.write(outstr)

    outfile.close()


# function calls + benchmarking

start = time.time()

intext = text_input()

word_list = split_text(intext)

clean_words = filter_fillers(word_list)

end = time.time()

print(f"Program took {end - start} seconds to run")
