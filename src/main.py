import time
import fileIn
import split
import filter
import thesaurusDB
import dictionary
import asyncio
import ProgramIntro
import dictFormat

# function calls + benchmarking

start = time.time()

ProgramIntro.title()

ProgramIntro.purpose()

intext = fileIn.text_input("input.txt")

word_list = split.split_text(intext, "text", " ")

clean_words = filter.filter_main(word_list)

synonym_dict = asyncio.run(dictionary.add_words(clean_words))

dictFormat.to_table(synonym_dict)

end = time.time()

# print(f"Program took {end - start} seconds to run")
