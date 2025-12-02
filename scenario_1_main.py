import sys
import os
from typing import TYPE_CHECKING
# Імпортуємо всі необхідні класи та функції з school_entities
from school_entities import School, load_data, display_message, display_statistical_info, display_charts, STREAMLIT_MODE

if STREAMLIT_MODE:
    import streamlit as st
    # Додамо імпорт Matplotlib для Streamlit, якщо його не було в school_entities
    import matplotlib.pyplot as plt


def main_scenario_1():
    """Головна функція для Сценарію 1: Ініціалізація, Статистика та Переведення Класів."""

    # --- Ініціалізація та Початковий Вивід ---

    # 1. Ініціалізація школи ПЕРЕД БУДЬ-ЯКИМ ЗАВАНТАЖЕННЯМ
    school = School("Школа №42")

    if STREAMLIT_MODE:
        st.set_page_config(layout="wide")
        st.title("📚 Сценарій 1: Ініціалізація та Статистика Школи")
        st.markdown("---")
    else:
        print("=====================================================")
        print("📚 Сценарій 1: Ініціалізація та Статистика Школи (Консольний Режим)")
        print("=====================================================")

    # --- 1. Завантаження даних ---
    display_message("--- 1. Завантаження даних ---", is_header=True)

    try:
        # Спроба завантажити дані з поточної директорії
        load_data(school, 'classes.csv', 'students.csv')

    except FileNotFoundError as e:
        # Критична обробка помилки: відсутність файлів
        error_message = f"Критична помилка: {e}. Переконайтеся, що файли classes.csv та students.csv знаходяться у директорії: {os.getcwd()}"
        display_message(error_message, is_error=True)

        if STREAMLIT_MODE:
            st.error("Критична помилка: Не знайдено файлів даних (classes.csv або students.csv).")
            st.warning(f"Поточна робоча директорія: {os.getcwd()}")
            st.stop()  # Зупиняємо Streamlit
        else:
            sys.exit(1)  # Зупиняємо консольне виконання
        return

    except Exception as e:
        # Обробка інших помилок завантаження
        display_message(f"Критична помилка завантаження: {e}", is_error=True)
        if not STREAMLIT_MODE:
            sys.exit(1)
        return

    # --- 2. Статистика (До Переведення) ---
    display_message("--- 2. Статистика (До Переведення) ---", is_header=True)
    display_message(f"**Стан школи:** {school}")
    display_statistical_info(school)

    # --- 3. Графіки (До Переведення) ---
    display_message("--- 3. Графіки (До Переведення) ---", is_header=True)
    display_charts(school)

    # --- 4. Переведення Класів на Рік Вперед ---
    display_message("--- 4. Переведення Класів на Рік Вперед ---", is_header=True)
    display_message("Викликаємо метод `promote_all_classes()`...")
    school.promote_all_classes()

    # --- 5. Статистика (Після Переведення) ---
    display_message("--- 5. Статистика (Після Переведення) ---", is_header=True)
    display_message(f"**Оновлений стан школи:** {school}")
    display_statistical_info(school)

    # Перевірка (Крок 5)
    if not STREAMLIT_MODE:
        print("\n--- Перевірка переведення ---")
        for name, school_class in school.get_classes().items():
            print(f"Клас: {name}, Паралель: {school_class.get_parallel()}, Учнів: {school_class.get_students_count()}")
    else:
        st.subheader("Перевірка переведення")
        for name, school_class in school.get_classes().items():
            st.write(
                f"Клас: **{name}**, Паралель: **{school_class.get_parallel()}**, Учнів: {school_class.get_students_count()}")

    # --- 6. Графіки (Після Переведення) ---
    display_message("--- 6. Графіки (Після Переведення) ---", is_header=True)
    display_charts(school)


if __name__ == '__main__':
    main_scenario_1()