"""
Purpose: to load the CSV file into the MySQL database
Parameters: none
Return: none
"""

import fileIn
import sqlite3

def convert():
    dataset = fileIn.text_input("../synonyms_dataset/synonyms.csv")
    
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    
    cursor.execute('CREATE TABLE thesaurus (word VARCHAR(100), part_of_speech VARCHAR(100), synonyms VARCHAR(250))')
    conn.commit()

    cursor.execute('INSERT INTO thesaurus VALUES ("ablated", "verb", "ablate|ablate")')

    cursor.execute('SELECT * FROM thesaurus') # select

    result = cursor.fetchall() # get all records as a 2D array

    return result
