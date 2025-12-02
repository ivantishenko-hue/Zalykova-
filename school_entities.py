import csv
from typing import List, Dict, Any, Tuple
import sys
import matplotlib.pyplot as plt

# Якщо Streamlit не встановлено, можна видалити наступний рядок
try:
    import streamlit as st
    STREAMLIT_MODE = True
except ImportError:
    STREAMLIT_MODE = False
    # print("Попередження: Бібліотека Streamlit не знайдена. Вивід буде тільки в командний рядок.")


# --- ООП Принцип: Інкапсуляція та Абстракція ---

class Student:
    """Сутність Учень."""

    def __init__(self, last_name: str, first_name: str, middle_name: str,
                 birth_year: int, gender: str, average_grade: float):
        self._last_name = last_name
        self._first_name = first_name
        self._middle_name = middle_name
        self._birth_year = birth_year
        self._gender = gender  # 'хлопець' або 'дівчина'
        self._average_grade = average_grade

    # Геттери
    def get_full_name(self) -> str:
        """Повертає ПІБ учня."""
        return f"{self._last_name} {self._first_name} {self._middle_name}"

    def get_birth_year(self) -> int:
        """Повертає рік народження."""
        return self._birth_year

    def get_gender(self) -> str:
        """Повертає стать."""
        return self._gender

    def get_average_grade(self) -> float:
        """Повертає середню оцінку."""
        return self._average_grade

    def __str__(self) -> str:
        return f"Учень: {self.get_full_name()}, Р.Н.: {self._birth_year}, Оцінка: {self._average_grade:.2f}"


class SchoolClass:
    """Сутність Клас."""

    def __init__(self, parallel: int, vertical: str):
        self._parallel = parallel  # 1, 2, ..., 11
        self._vertical = vertical  # А, Б, В, ...
        self._students: List[Student] = []

    # Геттери
    def get_name(self) -> str:
        """Повертає назву класу (напр., '7А')."""
        return f"{self._parallel}{self._vertical}"

    def get_parallel(self) -> int:
        """Повертає номер паралелі."""
        return self._parallel

    def get_vertical(self) -> str:
        """Повертає літеру вертикалі."""
        return self._vertical

    def get_students_count(self) -> int:
        """Повертає кількість учнів у класі."""
        return len(self._students)

    def get_students(self) -> List[Student]:
        """Повертає список об'єктів учнів."""
        return self._students

    # Методи керування
    def add_student(self, student: Student):
        """Додає учня до класу."""
        self._students.append(student)

    # Метод для переведення класів (Крок 4)
    def promote_class(self):
        """Переводить клас на наступну паралель."""
        if self._parallel < 11:
            self._parallel += 1

    def __str__(self) -> str:
        return f"Клас: {self.get_name()}, Учнів: {self.get_students_count()}"


class School:
    """Сутність Школа. Агрегує класи та працівників."""

    def __init__(self, name: str):
        self._name = name
        self._classes: Dict[str, SchoolClass] = {}  # Ключ: назва класу (напр., '7А')
        self._employees: List['Employee'] = []

    # Методи керування класами
    def add_class(self, school_class: SchoolClass):
        """Додає клас до школи."""
        self._classes[school_class.get_name()] = school_class

    def get_classes(self) -> Dict[str, SchoolClass]:
        """Повертає словник усіх класів."""
        return self._classes

    def get_all_students(self) -> List[Student]:
        """Повертає список усіх учнів у школі."""
        all_students: List[Student] = []
        for school_class in self._classes.values():
            all_students.extend(school_class.get_students())
        return all_students

    # Методи керування працівниками
    def add_employee(self, employee: 'Employee'):
        """Додає працівника до школи."""
        self._employees.append(employee)

    def get_employees(self) -> List['Employee']:
        """Повертає список усіх працівників."""
        return self._employees

    # Метод переведення класів (Сценарій 1, крок 4)
    def promote_all_classes(self):
        """Переводить всі класи на один рік вперед."""

        new_classes: Dict[str, SchoolClass] = {}

        # 1. Створюємо список класів, що залишаються
        current_classes_list = list(self._classes.values())

        for school_class in current_classes_list:
            current_parallel = school_class.get_parallel()
            old_name = school_class.get_name()

            if current_parallel == 11:
                # 11 клас зникає
                print(f"Клас {old_name} (11-й) завершує навчання і видаляється.")
                continue

            # Кожна паралель збільшується на 1
            school_class.promote_class()
            new_name = school_class.get_name()

            new_classes[new_name] = school_class

            if new_name != old_name:
                print(f"Клас {old_name} переведено на {new_name}.")

        # 2. Оновлюємо список класів школи
        self._classes = new_classes

        # 3. Перевірка: 1-й клас відсутній
        one_class_found = any(c.get_parallel() == 1 for c in self._classes.values())
        if not one_class_found:
            print("Успішно: 1-й клас відсутній після переведення.")

    def __str__(self) -> str:
        return f"Школа: {self._name}, Класів: {len(self._classes)}, Працівників: {len(self._employees)}"


# --- ООП Принцип: Наслідування та Поліморфізм ---

class Employee:
    """Базовий клас для всіх працівників."""

    def __init__(self, last_name: str, first_name: str, middle_name: str, base_salary: int):
        self._last_name = last_name
        self._first_name = first_name
        self._middle_name = middle_name
        self._base_salary = base_salary
        self._final_salary: float = 0.0

    def get_full_name(self) -> str:
        """Повертає ПІБ працівника."""
        return f"{self._last_name} {self._first_name} {self._middle_name}"

    def get_base_salary(self) -> int:
        """Повертає базову ставку."""
        return self._base_salary

    def get_final_salary(self) -> float:
        """Повертає розраховану зарплату."""
        return self._final_salary

    def calculate_salary(self) -> float:
        """Розраховує зарплату."""
        raise NotImplementedError("Метод calculate_salary має бути реалізований у дочірніх класах.")

    def __str__(self) -> str:
        return f"Працівник: {self.get_full_name()}, Ставка: {self._base_salary}"


class Director(Employee):
    """Працівник: Директор."""

    def __init__(self, last_name: str, first_name: str, middle_name: str,
                 pedagogical_experience: int, management_experience: int):
        super().__init__(last_name, first_name, middle_name, base_salary=15000)
        self._pedagogical_experience = pedagogical_experience
        self._management_experience = management_experience

    def calculate_salary(self) -> float:
        """Зарплата = базова ставка * пед. стаж / 50 + стаж керування * 500"""
        salary = (self._base_salary * self._pedagogical_experience / 50) + \
                 (self._management_experience * 500)
        self._final_salary = salary
        return salary


class Teacher(Employee):
    """Працівник: Вчитель."""

    def __init__(self, last_name: str, first_name: str, middle_name: str,
                 pedagogical_experience: int):
        super().__init__(last_name, first_name, middle_name, base_salary=12000)
        self._pedagogical_experience = pedagogical_experience

    def calculate_salary(self) -> float:
        """Зарплата = базова ставка * пед. стаж / 30"""
        salary = (self._base_salary * self._pedagogical_experience / 30)
        self._final_salary = salary
        return salary


class Guard(Employee):
    """Працівник: Охоронець."""

    def __init__(self, last_name: str, first_name: str, middle_name: str,
                 total_experience: int):
        super().__init__(last_name, first_name, middle_name, base_salary=11000)
        self._total_experience = total_experience

    def calculate_salary(self) -> float:
        """Зарплата = базова ставка + загальний досвід * 250"""
        salary = self._base_salary + (self._total_experience * 250)
        self._final_salary = salary
        return salary


# Встановлення кодування для коректного відображення української мови в Matplotlib
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.unicode_minus'] = False  # Для коректного відображення мінуса


def display_message(message: str, is_error: bool = False, is_header: bool = False):
    """Допоміжна функція для виводу повідомлень як в Streamlit, так і в консоль."""
    global STREAMLIT_MODE
    if STREAMLIT_MODE:
        if is_header:
            st.header(message.replace("--- ", "").replace(" ---", ""))
        elif is_error:
            st.error(message)
        else:
            st.write(message)
    else:
        print(message)


def load_data(school: School, classes_filepath: str, students_filepath: str):
    """
    Крок 1: Завантаження інформації про класи та учнів з файлів CSV
    (без використання pandas).
    """
    # 1а. Завантаження класів
    try:
        with open(classes_filepath, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            header = next(reader)  # Пропускаємо заголовок

            if header != ['parallel', 'vertical']:
                display_message(f"Помилка формату файлу: Очікується ['parallel', 'vertical'], отримано {header}", True)
                return

            for row in reader:
                if len(row) == 2:
                    try:
                        parallel = int(row[0])
                        vertical = row[1]
                        school_class = SchoolClass(parallel=parallel, vertical=vertical)
                        school.add_class(school_class)
                    except ValueError:
                        display_message(f"Помилка конвертації даних у рядку: {row}", True)

        display_message(f"Успішно завантажено {len(school.get_classes())} класів.")
    except FileNotFoundError:
        display_message(f"Файл класів '{classes_filepath}' не знайдено.", True)
        # Видаляємо sys.exit(1) тут, щоб обробляти його у головному сценарії.
        raise
    except Exception as e:
        display_message(f"Помилка завантаження класів: {e}", True)
        raise

    # 1b. Завантаження учнів
    try:
        with open(students_filepath, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            header = next(reader)  # Пропускаємо заголовок

            expected_header = ['last_name', 'first_name', 'middle_name', 'birth_year', 'gender', 'average_grade',
                               'class_name']
            if header != expected_header:
                display_message(f"Помилка формату файлу: Очікується {expected_header}, отримано {header}", True)
                return

            for row in reader:
                if len(row) == 7:
                    try:
                        student = Student(
                            last_name=row[0],
                            first_name=row[1],
                            middle_name=row[2],
                            birth_year=int(row[3]),
                            gender=row[4],
                            average_grade=float(row[5])
                        )
                        class_name = row[6]
                        if class_name in school.get_classes():
                            school.get_classes()[class_name].add_student(student)
                        else:
                            display_message(
                                f"Попередження: Клас {class_name} для учня {student.get_full_name()} не знайдено.")
                    except (ValueError, IndexError) as e:
                        display_message(f"Помилка конвертації даних учня у рядку {row}: {e}", True)

        display_message(f"Успішно завантажено учнів.")
    except FileNotFoundError:
        display_message(f"Файл учнів '{students_filepath}' не знайдено.", True)
        # Видаляємо sys.exit(1) тут, щоб обробляти його у головному сценарії.
        raise
    except Exception as e:
        display_message(f"Помилка завантаження учнів: {e}", True)
        raise


def display_statistical_info(school: School):
    """
    Крок 2: Виведення статистичної інформації.
    """
    all_students = school.get_all_students()
    num_students = len(all_students)
    display_message("📊 Статистична Інформація про Школу", is_header=True)

    if num_students == 0:
        display_message("Немає даних про учнів для відображення статистики.")
        return

    # 2a. Загальна кількість учнів у школі
    display_message(f"* **Загальна кількість учнів:** **{num_students}**")

    # 2b. Відсоток хлопців та дівчат
    male_count = sum(1 for student in all_students if student.get_gender().lower() == 'хлопець')
    female_count = num_students - male_count

    percent_male = (male_count / num_students) * 100 if num_students > 0 else 0
    percent_female = (female_count / num_students) * 100 if num_students > 0 else 0

    display_message(f"* **Відсоток хлопців:** **{percent_male:.2f}%** ({male_count} осіб)")
    display_message(f"* **Відсоток дівчат:** **{percent_female:.2f}%** ({female_count} осіб)")

    # 2c, 2d, 2e. Статистика по класах
    class_counts = {c.get_name(): c.get_students_count() for c in school.get_classes().values()}
    non_empty_counts = [count for count in class_counts.values() if count > 0]

    avg_students_per_class = sum(class_counts.values()) / len(class_counts) if class_counts else 0
    display_message(f"* **Середня кількість учнів у класах:** **{avg_students_per_class:.2f}**")

    if non_empty_counts:
        # 2d. Максимальна кількість учнів
        max_students = max(non_empty_counts)
        max_classes = [name for name, count in class_counts.items() if count == max_students]
        display_message(f"* **Максимальна кількість учнів:** **{max_students}** (у класах: {', '.join(max_classes)})")

        # 2e. Мінімальна кількість учнів
        min_students = min(non_empty_counts)
        min_classes = [name for name, count in class_counts.items() if count == min_students]
        display_message(f"* **Мінімальна кількість учнів:** **{min_students}** (у класах: {', '.join(min_classes)})")


def get_student_data_list(school: School) -> List[Dict[str, Any]]:
    """Повертає список словників з даними учнів для візуалізації."""
    data: List[Dict[str, Any]] = []

    # Сортуємо класи за паралеллю та вертикаллю, щоб графіки виглядали логічно
    sorted_classes = sorted(school.get_classes().values(), key=lambda c: (c.get_parallel(), c.get_vertical()))

    for school_class in sorted_classes:
        class_name = school_class.get_name()
        parallel = school_class.get_parallel()
        vertical = school_class.get_vertical()

        for student in school_class.get_students():
            data.append({
                'class_name': class_name,
                'parallel': parallel,
                'vertical': vertical,
                'birth_year': student.get_birth_year(),
                'average_grade': student.get_average_grade()
            })
    return data


def display_charts(school: School):
    """
    Крок 3: Візуалізація за допомогою графіків.
    Використовує matplotlib.
    """
    display_message("📈 Візуалізація Даних", is_header=True)

    data = get_student_data_list(school)

    if not data:
        display_message("Немає даних про учнів для побудови графіків.")
        return

    # --- 3a. Розподіл кількості учнів по паралелях ---
    display_message("#### 3a. Розподіл кількості учнів по паралелях")
    parallel_counts: Dict[int, int] = {}
    for item in data:
        parallel = item['parallel']
        parallel_counts[parallel] = parallel_counts.get(parallel, 0) + 1

    parallels = sorted(parallel_counts.keys())
    counts = [parallel_counts[p] for p in parallels]

    fig_parallel, ax_parallel = plt.subplots()
    ax_parallel.bar(parallels, counts, color='teal')
    ax_parallel.set_title("Кількість учнів по паралелях")
    ax_parallel.set_xlabel("Паралель")
    ax_parallel.set_ylabel("Кількість учнів")
    ax_parallel.set_xticks(parallels)
    if STREAMLIT_MODE:
        st.pyplot(fig_parallel)
    else:
        plt.show()

    # --- 3b. Розподіл середньої кількості учнів по вертикалях ---
    display_message("#### 3b. Розподіл середньої кількості учнів по вертикалях")

    # Розрахунок кількості учнів у кожній вертикалі
    vertical_counts_by_class: Dict[str, List[int]] = {}

    for school_class in school.get_classes().values():
        vertical = school_class.get_vertical()
        count = school_class.get_students_count()
        if vertical not in vertical_counts_by_class:
            vertical_counts_by_class[vertical] = []
        vertical_counts_by_class[vertical].append(count)

    if len(vertical_counts_by_class) > 1:
        verticals = sorted(vertical_counts_by_class.keys())
        counts_list = [vertical_counts_by_class[v] for v in verticals]

        fig_vertical, ax_vertical = plt.subplots()
        # Box Plot: відображає розподіл кількості учнів для кожної вертикалі
        ax_vertical.boxplot(counts_list, labels=verticals, patch_artist=True)
        ax_vertical.set_title("Розподіл кількості учнів по вертикалях (Box Plot)")
        ax_vertical.set_xlabel("Вертикаль")
        ax_vertical.set_ylabel("Кількість учнів у класі")
        if STREAMLIT_MODE:
            st.pyplot(fig_vertical)
        else:
            plt.show()
    else:
        display_message("Недостатньо різних вертикалей для побудови Box Plot.")

    # --- 3c. Лінійний графік кількості учнів від року народження ---
    display_message("#### 3c. Лінійний графік кількості учнів від року народження")
    birth_year_counts: Dict[int, int] = {}
    for item in data:
        year = item['birth_year']
        birth_year_counts[year] = birth_year_counts.get(year, 0) + 1

    years = sorted(birth_year_counts.keys())
    counts = [birth_year_counts[y] for y in years]

    fig_year, ax_year = plt.subplots()
    ax_year.plot(years, counts, marker='o', color='green')
    ax_year.set_title("Кількість учнів за роком народження")
    ax_year.set_xlabel("Рік народження")
    ax_year.set_ylabel("Кількість учнів")
    ax_year.set_xticks(years)
    if STREAMLIT_MODE:
        st.pyplot(fig_year)
    else:
        plt.show()

    # --- 3d. Графік залежності scatter середньої оцінки учнів від класу ---
    display_message("#### 3d. Графік залежності scatter середньої оцінки учнів від класу")

    class_names = [item['class_name'] for item in data]
    grades = [item['average_grade'] for item in data]
    parallels = [item['parallel'] for item in data]  # Використовуємо паралель для кольору

    # Перетворюємо назви класів у числові індекси для scatter plot (якщо класів багато)
    unique_class_names = sorted(list(set(class_names)))
    class_to_index = {name: i for i, name in enumerate(unique_class_names)}
    class_indices = [class_to_index[name] for name in class_names]

    fig_scatter, ax_scatter = plt.subplots(figsize=(10, 6))

    # Використовуємо кольори на основі паралелей
    scatter = ax_scatter.scatter(class_indices, grades, c=parallels, cmap='Spectral', s=100)

    # Додаємо легенду кольорів
    cbar = fig_scatter.colorbar(scatter, ax=ax_scatter)
    cbar.set_label('Паралель')

    ax_scatter.set_title("Залежність середньої оцінки учнів від класу (Scatter)")
    ax_scatter.set_xlabel("Клас")
    ax_scatter.set_ylabel("Середня оцінка")
    ax_scatter.set_xticks(range(len(unique_class_names)))
    ax_scatter.set_xticklabels(unique_class_names, rotation=45, ha='right')
    plt.tight_layout()
    if STREAMLIT_MODE:
        st.pyplot(fig_scatter)
    else:
        plt.show()