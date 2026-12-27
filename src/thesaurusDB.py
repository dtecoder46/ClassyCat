"""
Purpose: to load the CSV file into the MySQL database
Parameters: word - the word to search for
Return: synonym - the corresponding synonym of a word
"""

import fileIn
import sqlite3
import split

def load_db(search_word, index):

    # CSV file input

    dataset = fileIn.text_input("../synonyms_dataset/synonyms.csv")
    
    # SQLite table setup

    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()

    cursor.execute('CREATE TABLE thesaurus (word VARCHAR(100), part_of_speech VARCHAR(100), synonym VARCHAR(250))')
    conn.commit()

    # Split CSV string by newlines

    CSV_rows = split.split_text(dataset, "csv", "\n")
    
    # CSV row loop
    
    ## the first row is the header, so we drop it from CSV_rows

    CSV_rows.pop(0)
    
    ## the last row is apparently blank, so drop it too

    num_rows = len(CSV_rows)
    CSV_rows.pop(num_rows - 1)

    # output = [] # for testing
    
    # add special words not included in the dataset
    
    if index == 1:
        cursor.execute('INSERT INTO thesaurus VALUES (\"openai\", \"noun\", \"ai\")')
        conn.commit()

    for row in CSV_rows:
        
        row_values = []
        
        """
        ## Splitting creates empty strings, so we need to ignore them since they can't be processed

        if row == "":
            continue
        """

        ### Splitting on commas is necessary for extracting individual values from each CSV row

        row_values = split.split_text(row, "csv", ",")
   
        ### insert the values of each row into the table

        # we only need one synonym, so split and take the first one
        
        synonyms = row_values[2].split(";")

        sql_str = f"INSERT INTO thesaurus VALUES (\"{row_values[0]}\", \"{row_values[1]}\", \"{synonyms[0]}\")"

        cursor.execute(sql_str)

        #output.append(row_values) # for testing

    # Table results
    
    cursor.execute(f"SELECT synonym FROM thesaurus WHERE word = '{search_word}'") # doesn't work for some reason, must use if statement
    result = cursor.fetchall()

    """
    cursor.execute("SELECT word, synonym FROM thesaurus")

    sql_output = cursor.fetchall()

    for tuple in sql_output:
        if (sql_output[0] == search_word):
            return sql_output[1]

    return "Not found"

    """

    return result
