class Library:
    def __init__(self, books):
        self.__books = []
    
    def add_books(self, book_name):
        if book_name != "":
            self.__books.append(book_name)
            return f"{book_name} added to the Library"
        else:
            return f"Invalid bookname"
    
    def remove_books(self, book_name):
        if book_name != "":
            if book_name in self.__books:
                self.__books.remove(book_name)
                return f"{book_name} is removed from the Library"
            else:
                return f"{book_name} not found in the Library"
        return f"Invalid bookname"
    def __str__(self):
        return f"Library has {len(self.__books)} books"
    
    def show_books(self):
        return f"List of books are: {self.__books}"

b1 = Library('')    
print(b1.add_books("Holy Bible"))
print(b1.add_books("Ikigai"))
print(b1.add_books("Atomic Habbits"))
print(b1.show_books())
print(b1.remove_books("Ikigai"))
print(b1.remove_books("Harry Potter"))  # not in list
print(b1)