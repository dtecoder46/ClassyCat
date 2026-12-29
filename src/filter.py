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

def filter_main(words):

    clean_words = []

    for word in words:

        clean_word = filter(word.lower())

        if clean_word == "":
            continue
        else:
            clean_words.append(clean_word)

    # testing

    outfile = open("../test/output.txt", "w")

    outstr = ""

    for word in clean_words:
        outstr += word + " "

    outstr = outstr.rstrip()

    outfile.write(outstr)

    outfile.close()

    # output

    return clean_words
