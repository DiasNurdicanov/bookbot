from stats import (
   get_num_words,
   get_num_character,
   get_sorted_list
)

import sys

def get_book_text(filepath):
  with open(filepath) as f:
    return f.read()

def print_report(book_path, num_words, sorted_list):
  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {book_path}...")
  print("----------- Word Count ----------")
  print(f"Found {num_words} total words")
  print("--------- Character Count -------")
  for item in sorted_list:
    if item["char"].isalpha():
      print(f"{item["char"]}: {item["num"]}")
  print("============= END ===============")

def main():
  if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

  book_path = sys.argv[1]
  book_content = get_book_text(book_path)
  num_words = get_num_words(book_content)
  num_characters = get_num_character(book_content)
  sorted_list = get_sorted_list(num_characters)

  print_report(book_path, num_words, sorted_list)
main()