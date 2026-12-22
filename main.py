import time # for benchmarking



def text_input():

    # Getting text input

    text_file = open("input.txt", "r")

    input_text = text_file.read()

    text_file.close()

    return input_text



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

# function calls + benchmarking

start = time.time()

intext = text_input()

word_list = split_text(intext)

end = time.time()

print(f"Program took {end - start} seconds to run")
