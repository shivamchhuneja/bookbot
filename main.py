from stats import get_num_words, get_char_count, sorted_dic
import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    path_of_file = str(sys.argv[1])


print("============ BOOKBOT ============")
print(f"Analyzing book found at {path_of_file}...")
print("----------- Word Count ----------")
word_count = get_num_words(path_of_file)
print(f"Found {word_count} total words")
print("--------- Character Count -------")
chars = get_char_count(path_of_file)
sorted = []
sorted = sorted_dic(chars)
for key, value in sorted.items():
    if key.isalpha():
        print(f"{key}: {value}")
