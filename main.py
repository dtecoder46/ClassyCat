import time # for benchmarking

"""
Purpose: to get contents of a text file
Parameters: none
Returns: input_text
"""

def text_input():

    # Getting text input

    text_file = open("input.txt", "r")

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

            no_newlines_wlist.append(split_wordnn[0])
            no_newlines_wlist.append(split_wordnn[1])
    
        else:
            no_newlines_wlist.append(word)

    return no_newlines_wlist

"""
Purpose: to remove unnecessary characters and irrelevant filler words
Parameters: word
Returns: word
"""

def filter(word):
     

"""
Purpose: to remove unnecessary characters and irrelevant filler words
Parameters: words
Returns: clean_words
"""

def filter_fillers(words):

    clean_words = []

    for word in words:

        clean_word = filter(word)

        clean_words.append(clean_word)        


# function calls + benchmarking

start = time.time()

intext = text_input()

word_list = split_text(intext)

end = time.time()

print(f"Program took {end - start} seconds to run")
