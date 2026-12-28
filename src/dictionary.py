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
    
    synonym = ""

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
            
            synonym.replace(".", "")

            char_index = synonym.find("|")
            
            if char_index != -1:
                synonym = synonym[0:char_index]

            print(synonym)

            #break # only get the first item of the iterable
    
    end = time.time()

    #print(end - start) # for benchmarking
