"""
Purpose: to load the CSV file into the MySQL database
Parameters: none
Return: none
"""

import fileIn
import sqlite3
import splitLib

def db():

    # CSV file input

    dataset = fileIn.text_input("../synonyms_dataset/synonyms.csv")
    
    # SQLite table setup

    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    
    cursor.execute('CREATE TABLE thesaurus (word VARCHAR(100), part_of_speech VARCHAR(100), synonyms VARCHAR(250))')
    conn.commit()
    
    # CSV row loop

    ## Split CSV string by newlines

    CSV_rows = splitLib.split_text(dataset, "csv", "\n")
    
    ## TODO: for loop

    ## Ignore any empty strings

    ### TODO: split each row commas
    
    ### insert the values of each row into the table

    cursor.execute('INSERT INTO thesaurus VALUES ("ablated", "verb", "ablate|ablate")')

    # Table results

    cursor.execute('SELECT * FROM thesaurus') # select

    result = cursor.fetchall() # get all records as a 2D array

    return CSV_rows
