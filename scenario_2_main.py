import csv
from typing import List, Dict, Any
# Важливий імпорт всіх класів із school_entities
from school_entities import School, Director, Teacher, Guard, Employee


def create_employees(school: School):
    """Крок 1: Створення об'єктів різних працівників."""

    print("--- 1. Створення об'єктів працівників ---")

    # Створення Директора
    director = Director(
        last_name="Коваль",
        first_name="Олександр",
        middle_name="Іванович",
        pedagogical_experience=25,
        management_experience=10
    )
    school.add_employee(director)
    print(f"Створено: Директор {director.get_full_name()} (Базова ставка: {director.get_base_salary()})")

    # Створення Вчителів
    teacher1 = Teacher(
        last_name="Поліщук",
        first_name="Марина",
        middle_name="Петрівна",
        pedagogical_experience=15
    )
    school.add_employee(teacher1)

    teacher2 = Teacher(
        last_name="Лисенко",
        first_name="Віталій",
        middle_name="Миколайович",
        pedagogical_experience=5
    )
    school.add_employee(teacher2)
    print(f"Створено: Вчитель {teacher1.get_full_name()} (Базова ставка: {teacher1.get_base_salary()})")
    print(f"Створено: Вчитель {teacher2.get_full_name()} (Базова ставка: {teacher2.get_base_salary()})")

    # Створення Охоронця
    guard = Guard(
        last_name="Григоренко",
        first_name="Василь",
        middle_name="Степанович",
        total_experience=8
    )
    school.add_employee(guard)
    print(f"Створено: Охоронець {guard.get_full_name()} (Базова ставка: {guard.get_base_salary()})")


def calculate_and_save_salaries(school: School, filename: str = 'salaries.csv'):
    """Крок 2 та 3: Розрахунок зарплат та збереження таблиці у файл CSV."""

    employees: List[Employee] = school.get_employees()
    salary_data: List[Dict[str, Any]] = []

    print("\n--- 2. Розрахунок зарплат ---")
    for employee in employees:
        # Поліморфний виклик методу calculate_salary()
        salary = employee.calculate_salary()

        employee_type = type(employee).__name__  # Визначення типу працівника

        print(f"Розраховано: {employee_type} {employee.get_full_name()} -> Зарплата: {salary:.2f} грн.")

        salary_data.append({
            'Тип': employee_type,
            'ПІБ': employee.get_full_name(),
            'Базова_Ставка': employee.get_base_salary(),
            'Розрахована_Зарплата': round(salary, 2)
        })

    # Створення та збереження CSV за допомогою стандартного модуля csv
    if salary_data:
        fieldnames = ['Тип', 'ПІБ', 'Базова_Ставка', 'Розрахована_Зарплата']

        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(salary_data)

            print(f"\n--- 3. Результати збережено у файл: '{filename}' ---")

            # Вивід вмісту файлу для перевірки (консольний режим)
            print("\nВміст файлу salaries.csv:")
            with open(filename, 'r', encoding='utf-8') as f:
                print(f.read())

        except Exception as e:
            print(f"Помилка при записі у CSV файл: {e}")

    else:
        print("\nНемає даних для збереження.")


def main_scenario_2():
    """Головна функція для Сценарію 2."""

    print("===================================================")
    print("💰 Сценарій 2: Керування Зарплатами Працівників Школи")
    print("===================================================")

    # Використовуємо об'єкт Школа для агрегації працівників
    school = School("Школа №42")

    # 1. Створення працівників
    create_employees(school)

    # 2. та 3. Розрахунок та збереження зарплат
    calculate_and_save_salaries(school)


# Виконання, якщо скрипт запущено в командному рядку
if __name__ == '__main__':
    main_scenario_2()