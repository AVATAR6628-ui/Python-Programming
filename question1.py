class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.readers = []

    def add_reader(self, name):
        if name not in self.readers:
            self.readers.append(name)
        else:
            print(f"{name} is already a reader of {self.title}.")

    def get_info(self):
        return {
            "title": self.title,
            "author": self.author,
            "readers": len(self.readers)
        }

    def __str__(self):
        info = self.get_info()
        return (f"Title: {info['title']}, Author: {info['author']}, "
                f"Readers: {info['readers']}")

    def __lt__(self, other):
        return self.pages < other.pages


def main():
    book1 = Book("Animal Farm", "George Orwell", 112)
    book2 = Book("The Hobbit", "J.R.R. Tolkien", 310)

    book1.add_reader("Ali")
    book1.add_reader("Sara")
    book1.add_reader("Ali")

    book2.add_reader("Reza")
    book2.add_reader("Maryam")
    book2.add_reader("Omid")

    print(book1)
    print(book2)
    print(f"{book1.title} ({book1.pages} pages) < "
          f"{book2.title} ({book2.pages} pages):", book1 < book2)


if __name__ == "__main__":
    main()
