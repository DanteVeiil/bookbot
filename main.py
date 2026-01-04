from stats import get_num_words, letters, order
import sys
def sort_on(items):
    return items["num"]


def counting():
    #book_path = 
    v = len(sys.argv)
    if v != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    count = get_num_words(book_path) 
    letter = letters(book_path)
    chars_list = order(letter)
    chars_list.sort(reverse=True, key=sort_on)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    for item in chars_list:
        if item["char"].isalpha():
            print(f"{item["char"]}: {item["num"]}")
    print ("============= END ===============")



counting()
