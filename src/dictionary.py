import thesaurusDB
import time

"""
Purpose: A function that creates a dictionary to classify words
Parameters: word_list
Return: none
"""

def add_words(word_list):
    
    synonym = ()
    
    # Search for every input word
    
    start = time.time()
   
    """

    # Before using enumerate

    index = 1

    for word in word_list: # how to iterate through a list with a time complexity lower than O(n)?
        
        result = thesaurusDB.load_db(word, index)
        #synonym += result[0] + "\n"
        
        if result == []:
            continue

        print(result[0])
        print("===========")

        if index == 10:
            break
        
        index += 1
    
    """
    
    #"""
    # After using enumerate

    for index, word in enumerate(word_list):
        
        result = thesaurusDB.load_db(word, index)

        if result == []:
            continue
        
        synonym_tuple = result[0]
        
        synonym_str = synonym_tiple[0]

        if index >= 10:
            break

    end = time.time()

    print(end - start)
    
    #"""
    
    """

    # Search for one word

    synonym = thesaurusDB.load_db("openai", index)
    print(synonym)
    
    """

