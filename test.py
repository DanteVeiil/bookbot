def get_book_text(frank):
    with open(frank) as f:
        book = f.read()
        return book

def main():
    f = get_book_text("./books/frankenstein.txt")
    fk = f.split()
    count = len(fk)
    resul = f"Found {count} total words"
    print (resul)

main()
