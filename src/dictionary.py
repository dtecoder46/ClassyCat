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

    # Search for every input word
    
    start = time.time()

    for index in range(20):
        
        # Search for every input word
        result = await asyncio.gather(db_runner(word_list[index], index))

        for item in result:
            
            if item == []:
                break

            synonym = item
            print(synonym)
            break # only get the first item of the iterable

    end = time.time()

    print(end - start)
