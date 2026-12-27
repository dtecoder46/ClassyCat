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
    
    cursor.execute('CREATE TABLE thesaurus (word VARCHAR(100), part_of_speech VARCHAR(100), synonym VARCHAR(250))')
    conn.commit()
    
    # Split CSV string by newlines

    CSV_rows = splitLib.split_text(dataset, "csv", "\n")
    
    # CSV row loop
    
    ## the first row is the header, so we drop it from CSV_rows

    CSV_rows.pop(0)
    
    ## the last row is apparently blank, so drop it too

    num_rows = len(CSV_rows)
    CSV_rows.pop(num_rows - 1)

    # output = [] # for testing

    for row in CSV_rows:
        
        row_values = []
        
        """
        ## Splitting creates empty strings, so we need to ignore them since they can't be processed

        if row == "":
            continue
        """

        ### Splitting on commas is necessary for extracting individual values from each CSV row

        row_values = splitLib.split_text(row, "csv", ",")
   
        ### insert the values of each row into the table

        # we only need one synonym, so split and take the first one

        synonyms = row_values[2].split(";")
        
        sql_str = f"INSERT INTO thesaurus VALUES (\"{row_values[0]}\", \"{row_values[1]}\", \"{synonyms[0]}\")"

        cursor.execute(sql_str)
            
        conn.commit()

        #output.append(row_values) # for testing

    # Table results

    cursor.execute('SELECT * FROM thesaurus') # select

    result = cursor.fetchall() # get all records as a 2D array

    return result
