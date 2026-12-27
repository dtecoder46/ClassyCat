import time
import fileIn
import split
import filter
import thesaurusDB

# function calls + benchmarking

start = time.time()

intext = fileIn.text_input("input.txt")

word_list = split.split_text(intext, " ", "text")

clean_words = filter.filter_main(word_list)

result = thesaurusDB.load_db()

print(result)

end = time.time()

print(f"Program took {end - start} seconds to run")
