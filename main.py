import sys
from stats import get_num_words, character_count, book_report

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents




def main(path_to_book):
    bookpath = path_to_book  
    bookfile = get_book_text(bookpath)
    print(book_report(bookfile, bookpath))

if __name__ == "__main__":
    if len(sys.argv) == 2:
        main(sys.argv[1])
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
