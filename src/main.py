import time
import fileIn
import splitLib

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

intext = fileIn.text_input()

word_list = splitLib.split_textfile(intext)

clean_words = filter_fillers(word_list)

end = time.time()

print(f"Program took {end - start} seconds to run")
