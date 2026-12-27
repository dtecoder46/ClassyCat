"""
Purpose: to turn input text into words
Parameters: input_text
Returns: no_newlines_wlist
"""
def split_textfile(input_text):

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
