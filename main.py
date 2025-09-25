import csv

library = {
    "Война и мир": {
        "author": "Л. Толстой",
        "year": 1869,
        "ratings": [5, 4, 5]
    },
    "Преступление и наказание": {
        "author": "Ф. Достоевский",
        "year": 1866,
        "ratings": [5, 5, 4]
    }
}


def show_menu():
    print("\n=== Библиотечная система ===")
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Найти книгу по названию")
    print("4. Удалить книгу")
    print("5. Добавить новую оценку книге")
    print("6. Книги выпущенные после года")
    print("7. Книги с рейтингом выше порога")
    print("8. Экспортировать в CSV")
    print("9. Импортировать из CSV")
    print("0. Выход")
    return input("Выберите действие: ")


def add_book():
    try:
        title = input("Введите название книги: ").strip()
        if not title:
            print("Название не может быть пустым!")
            return

        if title in library:
            print("Книга с таким названием уже существует!")
            return

        author = input("Введите автора книги: ").strip()
        if not author:
            print("Автор не может быть пустым!")
            return

        year = int(input("Введите год издания: "))
        if year < 0 or year >= 2025:
            print("Некорректный год!")
            return

        ratings_input = input("Введите оценки через запятую (1-5): ")
        ratings = [int(r.strip()) for r in ratings_input.split(',')] if ratings_input else []

        for r in ratings:
            if r < 1 or r > 5:
                print("Оценки должны быть в диапазоне от 1 до 5!")
                return

        library[title] = {
            "author": author,
            "year": year,
            "ratings": ratings
        }
        print("Книга успешно добавлена!")

    except ValueError:
        print("Ошибка ввода числового значения!")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


def show_books():
    if not library:
        print("Библиотека пуста!")
        return

    for title, info in library.items():
        avg_rating = sum(info['ratings']) / len(info['ratings']) if info['ratings'] else 0
        print(f"\nНазвание: {title}")
        print(f"Автор: {info['author']}")
        print(f"Год: {info['year']}")
        print(f"Оценки: {info['ratings']}")
        print(f"Средний рейтинг: {avg_rating:.2f}")


def find_book():
    title = input("Введите название книги для поиска: ").strip()
    found = False

    for book_title in library:
        if book_title.lower() == title.lower():
            info = library[book_title]
            avg_rating = sum(info['ratings']) / len(info['ratings']) if info['ratings'] else 0
            print(f"\nНайдена книга:")
            print(f"Название: {book_title}")
            print(f"Автор: {info['author']}")
            print(f"Год: {info['year']}")
            print(f"Оценки: {info['ratings']}")
            print(f"Средний рейтинг: {avg_rating:.2f}")
            found = True
            break
    else:
        print("Книга не найдена!")


def delete_book():
    title = input("Введите название книги для удаления: ").strip()
    if title in library:
        del library[title]
        print("Книга удалена!")
    else:
        print("Книга не найдена!")


def add_rating():
    title = input("Введите название книги: ").strip()
    if title not in library:
        print("Книга не найдена!")
        return

    try:
        rating = int(input("Введите новую оценку (1-5): "))
        if rating < 1 or rating > 5:
            print("Оценка должна быть от 1 до 5!")
            return

        library[title]['ratings'].append(rating)
        print("Оценка добавлена!")

    except ValueError:
        print("Ошибка ввода числа!")


def books_after_year():
    try:
        year = int(input("Введите год: "))
        found = False

        for title, info in library.items():
            if info['year'] > year:
                avg_rating = sum(info['ratings']) / len(info['ratings']) if info['ratings'] else 0
                print(f"\n{title} ({info['year']})")
                print(f"Автор: {info['author']}")
                print(f"Рейтинг: {avg_rating:.2f}")
                found = True

        if not found:
            print("Книги не найдены!")

    except ValueError:
        print("Ошибка ввода года!")


def books_above_rating():
    try:
        threshold = float(input("Введите порог рейтинга: "))
        found = False

        for title, info in library.items():
            if info['ratings']:
                avg_rating = sum(info['ratings']) / len(info['ratings'])
                if avg_rating > threshold:
                    print(f"\n{title} - {avg_rating:.2f}")
                    found = True

        if not found:
            print("Книги не найдены!")

    except ValueError:
        print("Ошибка ввода числа!")


def export_to_csv():
    try:
        with open('library.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=';')
            writer.writerow(['Название', 'Автор', 'Год', 'Оценки'])

            for title, info in library.items():
                ratings_str = ','.join(map(str, info['ratings']))
                writer.writerow([title, info['author'], info['year'], ratings_str])

        print("Данные экспортированы в library.csv!")

    except Exception as e:
        print(f"Ошибка при экспорте: {e}")
    else:
        print("Экспорт завершен успешно!")
    finally:
        print("Операция экспорта завершена.")


def import_from_csv():
    try:
        with open('library.csv', 'r', encoding='utf-8') as file:
            reader = csv.reader(file, delimiter=';')
            next(reader)  # Пропускаем заголовок

            for row in reader:
                if len(row) != 4:
                    continue

                title, author, year, ratings = row
                library[title] = {
                    'author': author,
                    'year': int(year),
                    'ratings': [int(r) for r in ratings.split(',')] if ratings else []
                }

        print("Данные импортированы из library.csv!")

    except FileNotFoundError:
        print("Файл library.csv не найден!")
    except Exception as e:
        print(f"Ошибка при импорте: {e}")
    else:
        print("Импорт завершен успешно!")
    finally:
        print("Операция импорта завершена.")


def main():
    while True:
        choice = show_menu()

        if choice == '0':
            print("До свидания!")
            break
        elif choice == '1':
            add_book()
        elif choice == '2':
            show_books()
        elif choice == '3':
            find_book()
        elif choice == '4':
            delete_book()
        elif choice == '5':
            add_rating()
        elif choice == '6':
            books_after_year()
        elif choice == '7':
            books_above_rating()
        elif choice == '8':
            export_to_csv()
        elif choice == '9':
            import_from_csv()
        else:
            print("Неверный выбор!")


if __name__ == "__main__":
    main()



