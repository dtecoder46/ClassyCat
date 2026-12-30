import thesaurusDB
import time
import asyncio

async def db_runner(word, index):
    result = thesaurusDB.load_db(word, index)
    return result

"""
Purpose: A function that creates a dictionary to classify words
Parameters: word_list
Return: none
"""

async def add_words(word_list):
    
    print("Please wait 1 minute for your text categories...")

    synonym = ""
    
    synonym_dict = {
    
    }

    start = time.time()

    # word_list partitions

    words1 = []
    words2 = []
    words3 = []
    words4 = []
    
    # List partitioning
    # Partition size: 50 words

    for index in range(len(word_list)):
        
        if index < 50:
            words1.append(word_list[index])
        elif index < 100:
            words2.append(word_list[index])
        elif index < 150:
            words3.append(word_list[index])
        elif index < 200:
            words4.append(word_list[index])

    for index in range(50):
        
        # Search for every input word
        # I assumed parallel processing + partitioning would improve run times, but apparently not
        result = await asyncio.gather(
                db_runner(words1[index], index), 
                db_runner(words2[index], index), 
                db_runner(words3[index], index), 
                db_runner(words4[index], index)
        )

        for item in result: # result is an iterable
            
            if item == []: # filtering out non-matches
                break

            synonym_tuple = item[0]
            
            synonym = synonym_tuple[0]
            search_word = synonym_tuple[1]

            synonym.replace(".", "")

            char_index = synonym.find("|")
            
            if char_index != -1:
                synonym = synonym[0:char_index]

            try:
               
                """
                This account for an edge case where a different word
                with the same synonym as a different word is entered into the dictionary

                Python dictionaries overwrite the previous value of a key if a copy of the key is entered,
                but I want to show all words under a synonym
                """

                # returns the value of the key if the key (synonym) already exists in the dictionary
                # if the synonym doesn't exist in the dictionary, .pop() returns an error, 
                # hence why I wrapped this in a try-except block

                original_input_word = synonym_dict.pop(synonym)

                new_input_word = search_word

                conjoined_words = original_input_word + ", " + new_input_word

                synonym_dict[synonym] = conjoined_words
                
            except:
                
                # entering a synonym and its corresponding input word(s) into a dictionary
                synonym_dict[search_word] = synonym

    end = time.time()
        
    return synonym_dict

    #print(end - start) # for benchmarking
