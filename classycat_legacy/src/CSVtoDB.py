"""
Purpose: to load the CSV file into the MySQL database
Parameters: none
Return: none
"""

import fileIn

def convert():
    dataset = fileIn.text_input("../synonyms_dataset/synonyms.csv")

    return dataset
