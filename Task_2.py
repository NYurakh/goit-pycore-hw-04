
def get_cats_info(path):
    """
    Read cat information from a file and return a list of dictionaries containing cat details.
    """
    cats_info = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                # Skip empty lines
                if not line:
                    continue

                parts = line.split(",")

                if len(parts) != 3:
                    print(
                        f"Некоректний рядок {line_number}: "
                        f"очікується формат 'ідентифікатор,ім'я,вік', "
                        f"отримано: {line!r}"
                    )
                    continue

                cat_id, cat_name, cat_age = (
                    part.strip() for part in parts
                )

                if not cat_id:
                    print(
                        f"Некоректний рядок {line_number}: "
                        f"відсутній ідентифікатор кота."
                    )
                    continue

                if not cat_name:
                    print(
                        f"Некоректний рядок {line_number}: "
                        f"відсутнє ім'я кота."
                    )
                    continue

                if not cat_age:
                    print(
                        f"Некоректний рядок {line_number}: "
                        f"відсутній вік кота."
                    )
                    continue

                cats_info.append(
                    {
                        "id": cat_id,
                        "name": cat_name,
                        "age": cat_age,
                    }
                )

    except FileNotFoundError:
        print(f"Файл {path!r} не знайдено.")
        return []

    except PermissionError:
        print(f"Немає дозволу на читання файлу {path!r}.")
        return []

    except UnicodeDecodeError:
        print(
            f"Не вдалося прочитати файл {path!r}: "
            f"неправильне кодування або файл пошкоджений."
        )
        return []

    except OSError as error:
        print(f"Помилка під час читання файлу {path!r}: {error}")
        return []

    return cats_info

#test functinon
if __name__ == "__main__":
    cats_info = get_cats_info("Task_2.txt")
    print(cats_info)

        