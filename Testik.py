import os

class Person:
    """Базовый класс для всех людей в системе"""
    def __init__(self, name):
        self.__name = name
    
    # геттер для имени
    def get_name(self):
        return self.__name
    
    # сеттер для имени
    def set_name(self, name):
        self.__name = name
    
    # базовый метод, который будет переопределен для каждой роли
    def show_info(self):
        return f"Имя: {self.__name}"


class Book:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author 
        self.__status = "доступна" 
    
    # геттеры
    def get_title(self):
        return self.__title
    
    def get_author(self):
        return self.__author
    
    def get_status(self):
        return self.__status
    
    # сеттер для статуса
    def set_status(self, status):
        self.__status = status
    
    def __str__(self):
        return f"{self.__title} - {self.__author} ({self.__status})"


# User наследует от Person
class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self.__borrowed_books = []
    
    # геттер для списка книг
    def get_borrowed_books(self):
        return self.__borrowed_books
    
    def add_borrowed_book(self, book_title):
        self.__borrowed_books.append(book_title)
    
    def remove_borrowed_book(self, book_title):
        if book_title in self.__borrowed_books:
            self.__borrowed_books.remove(book_title)
            return True
        return False
    
    # переопределение метода show_info
    def show_info(self):
        base_info = super().show_info()
        books_count = len(self.__borrowed_books)
        return f"{base_info}, Книг на руках: {books_count}"
    
    def show_my_books(self):
        """Показать книги пользователя"""
        if not self.__borrowed_books:
            print("У вас нет взятых книг")
        else:
            print("Ваши книги:")
            for book_title in self.__borrowed_books:
                print(f"- {book_title}")


# Librarian наследует от Person
class Librarian(Person):
    def __init__(self, name):
        super().__init__(name)
    
    # переопределение метода show_info
    def show_info(self):
        base_info = super().show_info()
        return f"{base_info} (Библиотекарь)"


class Library:
    """Главный класс"""
    def __init__(self):
        self.__books = []  
        self.__users = []  
        self.__librarians = []  
    
    # геттеры для списков
    def get_books(self):
        return self.__books
    
    def get_users(self):
        return self.__users
    
    def get_librarians(self):
        return self.__librarians
    
    def add_book(self, book):
        self.__books.append(book)
    
    def add_user(self, user):
        self.__users.append(user)
    
    def add_librarian(self, librarian):
        self.__librarians.append(librarian)
    
    def remove_book(self, book):
        self.__books.remove(book)
    
    def load_data(self):
        """Загрузить все данные из файлов"""
        # Загружаем книги
        if os.path.exists("books.txt"):
            with open("books.txt", "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        parts = line.strip().split(";")
                        if len(parts) >= 3:
                            book = Book(parts[0], parts[1])
                            book.set_status(parts[2])
                            self.add_book(book)
        
        # Загружаем пользователей
        if os.path.exists("users.txt"):
            with open("users.txt", "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        parts = line.strip().split(";")
                        if len(parts) >= 2:
                            user = User(parts[0])
                            # Загружаем взятые книги
                            if len(parts) > 1 and parts[1]:
                                for book_title in parts[1].split(","):
                                    user.add_borrowed_book(book_title)
                            self.add_user(user)
        
        # Загружаем библиотекарей
        if os.path.exists("librarians.txt"):
            with open("librarians.txt", "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        self.add_librarian(Librarian(line.strip()))
    
    def save_data(self):
        """Сохранить все данные в файлы"""
        # Сохраняем книги
        with open("books.txt", "w", encoding="utf-8") as f:
            for book in self.get_books():
                f.write(f"{book.get_title()};{book.get_author()};{book.get_status()}\n")
        
        # Сохраняем пользователей
        with open("users.txt", "w", encoding="utf-8") as f:
            for user in self.get_users():
                books_str = ",".join(user.get_borrowed_books())
                f.write(f"{user.get_name()};{books_str}\n")
        
        # Сохраняем библиотекарей
        with open("librarians.txt", "w", encoding="utf-8") as f:
            for librarian in self.get_librarians():
                f.write(f"{librarian.get_name()}\n")
    
    # ФУНКЦИИ БИБЛИОТЕКАРЯ
    
    def librarian_menu(self):
        """Меню библиотекаря"""
        while True:
            print("\n" + "="*30)
            print("МЕНЮ БИБЛИОТЕКАРЯ")
            print("1. Добавить новую книгу")
            print("2. Удалить книгу")
            print("3. Зарегистрировать нового пользователя")
            print("4. Просмотреть всех пользователей")
            print("5. Просмотреть все книги")
            print("6. Выйти из системы")
            
            choice = input("Выберите действие: ")
            
            if choice == "1":
                self.add_book_menu()
            elif choice == "2":
                self.remove_book_menu()
            elif choice == "3":
                self.register_user()
            elif choice == "4":
                self.show_all_users()
            elif choice == "5":
                self.show_all_books()
            elif choice == "6":
                break
            else:
                print("Некорректный выбор!")
    
    def add_book_menu(self):
        """Добавить новую книгу (меню)"""
        title = input("Введите название книги: ")
        author = input("Введите автора книги: ")
        
        new_book = Book(title, author)
        self.add_book(new_book)
        print(f"Книга '{title}' добавлена!")
    
    def remove_book_menu(self):
        """Удалить книгу (меню)"""
        self.show_all_books()
        
        title = input("Введите название книги для удаления: ")
        
        for book in self.get_books():
            if book.get_title().lower() == title.lower():
                # Проверка
                if book.get_status() == "выдана":
                    print("Нельзя удалить книгу, которая выдана читателю!")
                    return
                
                # Удаляем книгу у всех пользователей
                for user in self.get_users():
                    user.remove_borrowed_book(book.get_title())
                
                self.remove_book(book)
                print(f"Книга '{title}' удалена!")
                return
        
        print("Книга не найдена!")
    
    def register_user(self):
        """Зарегистрировать нового пользователя"""
        name = input("Введите имя нового пользователя: ")
        
        for user in self.get_users():
            if user.get_name().lower() == name.lower():
                print("Пользователь с таким именем уже существует!")
                return
        
        new_user = User(name)
        self.add_user(new_user)
        print(f"Пользователь '{name}' зарегистрирован!")
    
    def show_all_users(self):
        """Показать всех пользователей"""
        if not self.get_users():
            print("Нет зарегистрированных пользователей")
            return
        
        print("\nСписок всех пользователей:")
        for user in self.get_users():
            # вызов метода show_info() для каждого пользователя
            print(f"- {user.show_info()}")
            borrowed_books = user.get_borrowed_books()
            if borrowed_books:
                print(f"  Взятые книги: {', '.join(borrowed_books)}")
    
    def show_all_books(self):
        """Показать все книги"""
        if not self.get_books():
            print("В библиотеке нет книг")
            return
        
        print("\nСписок всех книг:")
        for i, book in enumerate(self.get_books(), 1):
            print(f"{i}. {book}")
    
    # ФУНКЦИИ ПОЛЬЗОВАТЕЛЯ
    
    def user_menu(self, user):
        """Меню пользователя"""
        while True:
            print("\n" + "="*30)
            print(f"МЕНЮ ПОЛЬЗОВАТЕЛЯ ({user.get_name()})")
            print("1. Просмотреть доступные книги")
            print("2. Взять книгу")
            print("3. Вернуть книгу")
            print("4. Мои книги")
            print("5. Выйти из системы")
            
            choice = input("Выберите действие: ")
            
            if choice == "1":
                self.show_available_books()
            elif choice == "2":
                self.borrow_book(user)
            elif choice == "3":
                self.return_book(user)
            elif choice == "4":
                user.show_my_books()
            elif choice == "5":
                break
            else:
                print("Некорректный выбор!")
    
    def show_available_books(self):
        """Показать доступные книги"""
        available_books = [book for book in self.get_books() 
                          if book.get_status() == "доступна"]
        
        if not available_books:
            print("Нет доступных книг")
            return
        
        print("\nДоступные книги:")
        for i, book in enumerate(available_books, 1):
            print(f"{i}. {book.get_title()} - {book.get_author()}")
    
    def borrow_book(self, user):
        """Взять книгу"""
        self.show_available_books()
        
        title = input("Введите название книги: ")
        
        for book in self.get_books():
            if book.get_title().lower() == title.lower():
                if book.get_status() == "доступна":
                    book.set_status("выдана")
                    user.add_borrowed_book(book.get_title())
                    print(f"Вы взяли книгу '{title}'")
                else:
                    print("Эта книга уже выдана!")
                return
        
        print("Книга не найдена!")
    
    def return_book(self, user):
        """Вернуть книгу"""
        borrowed_books = user.get_borrowed_books()
        if not borrowed_books:
            print("У вас нет взятых книг")
            return
        
        print("Ваши книги:")
        for book_title in borrowed_books:
            print(f"- {book_title}")
        
        title = input("Введите название книги для возврата: ")
        
        if user.remove_borrowed_book(title):
            for book in self.get_books():
                if book.get_title() == title:
                    book.set_status("доступна")
                    break
            print(f"Книга '{title}' возвращена!")
        else:
            print("У вас нет такой книги!")
    
    def login(self):
        """Вход в систему"""
        print("="*40)
        print("БИБЛИОТЕЧНАЯ СИСТЕМА")
        print("="*40)
        
        while True:
            print("\nВыберите роль:")
            print("1. Библиотекарь")
            print("2. Пользователь")
            print("3. Выйти из программы")
            
            role = input("Ваш выбор: ")
            
            if role == "1":
                self.librarian_login()
            elif role == "2":
                self.user_login()
            elif role == "3":
                print("До свидания!")
                self.save_data()
                return
            else:
                print("Некорректный выбор!")
    
    def librarian_login(self):
        """Вход библиотекаря"""
        name = input("Введите ваше имя: ")
        
        for librarian in self.get_librarians():
            if librarian.get_name().lower() == name.lower():
                print(f"Добро пожаловать, {name}!")
                # ПОЛИМОРФИЗМ: вызов метода show_info() для библиотекаря
                print(f"Статус: {librarian.show_info()}")
                self.librarian_menu()
                return
        
        print("Библиотекарь не найден!")
    
    def user_login(self):
        """Вход пользователя"""
        name = input("Введите ваше имя: ")
        
        for user in self.get_users():
            if user.get_name().lower() == name.lower():
                print(f"Добро пожаловать, {name}!")
                # ПОЛИМОРФИЗМ: вызов метода show_info() для пользователя
                print(f"Статус: {user.show_info()}")
                self.user_menu(user)
                return
        
        print("Пользователь не найден! Обратитесь к библиотекарю для регистрации.")


def main():
    library = Library()
    
    if not os.path.exists("books.txt"):
        library.add_book(Book("Война и мир", "Лев Толстой"))
        library.add_book(Book("Преступление и наказание", "Фёдор Достоевский"))
        library.add_book(Book("Мастер и Маргарита", "Михаил Булгаков"))
    
    if not os.path.exists("librarians.txt"):
        library.add_librarian(Librarian("Анна"))
    
    if not os.path.exists("users.txt"):
        library.add_user(User("Иван"))

    library.load_data()
    
    library.login()


if __name__ == "__main__":
    main()