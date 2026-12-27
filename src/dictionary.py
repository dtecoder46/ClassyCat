import thesaurusDB

"""
Purpose: A function that creates a dictionary to classify words
Parameters: word_list
Return: none
"""

def add_words(word_list):

    index = 1

    # Search for every input word

    """
    for word in word_list:
        synonym = thesaurusDB.load_db(word, index)
        index += 1
    """
    
    # Search for one word

    synonym = thesaurusDB.load_db("openai", index)
    print(synonym)
