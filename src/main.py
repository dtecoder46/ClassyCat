import time
import fileIn
import splitLib
import filterLib

# function calls + benchmarking

start = time.time()

intext = fileIn.text_input()

word_list = splitLib.split_textfile(intext)

clean_words = filterLib.filter_fillers(word_list)

end = time.time()

print(f"Program took {end - start} seconds to run")
