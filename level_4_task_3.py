# Створіть клас "Книготека" з можливістю додавання та видалення книг,
# а також виведення списку усіх книг.

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title):
        self.books.append(title)
        print("Книгу додано:", title)

    def remove_book(self, title):
        if title in self.books:
            self.books.remove(title)
            print("Книгу видалено:", title)
        else:
            print("Такої книги немає у книготеці:", title)

    def show_books(self):
        if len(self.books) == 0:
            print("Книготека порожня")
        else:
            print("Список книг:")
            for book in self.books:
                print("-", book)


library = Library()

library.add_book("Кобзар")
library.add_book("Лісова пісня")
library.add_book("Захар Беркут")

library.show_books()

library.remove_book("Лісова пісня")

library.show_books()