

def total_salary(path):
    """Analyze a salary file and return the total and average salary."""
    total = 0.0
    count = 0
    try: 
        with open(path, 'r', encoding='utf-8') as file:
            for line_number, line in enumerate(file, start=1):
                cleaned_line = line.strip()

                # Skip empty lines
                if not cleaned_line:
                    continue

                parts = cleaned_line.split(",")

                if len(parts) != 2:
                    print(
                        f"Некоректний рядок: {line_number}: "
                        f"очікується формат 'ім'я,зарплата', "
                        f"отримано: {cleaned_line}"
                    )
                    continue

                developer_name, salary_str = parts
                developer_name = developer_name.strip()
                salary_str = salary_str.strip()

                if not developer_name:
                    print("Некоректний рядок {line_number}: ім'я розробника не може бути порожнім.")
                    continue

                if not salary_str:
                    print(f"Некоректний рядок {line_number}: відснтня зарплата для {developer_name!r}.")
                    continue

                try: 
                    salary = float(salary_str)
                except ValueError:
                    print(
                        f"Некоректний рядок {line_number}: "
                        f"зарплата {salary_str!r} не є числом."
                    )
                    continue

                if salary < 0: 
                    print(
                        f"Некоректний рядок {line_number}: "
                        f"зарплата не може бути від'ємною."
                    )
                    continue

                total +=salary
                count += 1

    except FileNotFoundError:
        print(f"Файл {path!r} не знайдено.")
        return 0, 0

    except PermissionError:
        print(f"Немає дозволу на читання файлу {path!r}.")
        return 0, 0

    except UnicodeDecodeError:
        print(
            f"Не вдалося прочитати файл {path!r}: "
            f"файл має неправильне кодування або пошкоджений."
        )
        return 0, 0

    except OSError as error:
        print(f"Помилка під час читання файлу {path!r}: {error}")
        return 0, 0

    if count == 0:
        print("У файлі не знайдено жодного коректного запису.")
        return 0, 0

    average = total / count
    return total, average


# test the function
if __name__ == "__main__":
    total, average = total_salary("Task_1.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")


