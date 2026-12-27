import time
import fileIn
import splitLib
import filterLib
import CSVtoDB

# function calls + benchmarking

start = time.time()

intext = fileIn.text_input("input.txt")

word_list = splitLib.split_text(intext, " ", "text")

clean_words = filterLib.filter_fillers(word_list)

print(CSVtoDB.convert())

end = time.time()

print(f"Program took {end - start} seconds to run")
