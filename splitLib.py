"""
Purpose: to split text by a delimiter and do extra preprocessing on text file contents
Parameters: input_text
Returns: output
"""
def split_text(inputtext, file_type, delimiter):

    # Text to individual words

    ## Assumption: all words are separated by spaces

    word_list = inputtext.split(delimiter)

    output = word_list

    if file_type.lower() == "text":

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

        output = no_newlines_wlist

    return output
