import sqlite3

DB_NAME = "it_company_python.db"


def create_connection():
    try:
        conn = sqlite3.connect(DB_NAME)
        return conn
    except sqlite3.Error as e:
        print(f"Помилка з'єднання: {e}")
        return None


def create_tables(conn):
    cursor = conn.cursor()

    sql_script = """
                 DROP TABLE IF EXISTS employees;
                 DROP TABLE IF EXISTS roles;
                 DROP TABLE IF EXISTS departments;

                 CREATE TABLE departments \
                 ( \
                     dept_id INTEGER PRIMARY KEY, \
                     name    TEXT NOT NULL
                 );

                 CREATE TABLE roles \
                 ( \
                     role_id INTEGER PRIMARY KEY, \
                     name    TEXT NOT NULL
                 );

                 CREATE TABLE employees \
                 ( \
                     emp_id     INTEGER PRIMARY KEY, \
                     full_name  TEXT NOT NULL, \
                     email      TEXT UNIQUE, \
                     dept_id    INTEGER, \
                     role_id    INTEGER, \
                     salary_usd REAL, \
                     FOREIGN KEY (dept_id) REFERENCES departments (dept_id), \
                     FOREIGN KEY (role_id) REFERENCES roles (role_id)
                 ); \
                 """
    cursor.executescript(sql_script)
    print("✅ Таблиці успішно створено (Крок 1)")


def insert_data(conn):
    cursor = conn.cursor()

    departments = [(1, 'R&D'), (2, 'HR'), (3, 'Sales')]
    cursor.executemany("INSERT INTO departments VALUES (?, ?)", departments)

    roles = [(1, 'Developer'), (2, 'Recruiter'), (3, 'Manager')]
    cursor.executemany("INSERT INTO roles VALUES (?, ?)", roles)

    employees = [
        (1, 'Ivan Kozak', 'ivan@it.com', 1, 1, 4000),
        (2, 'Oksana Petrenko', 'oksana@it.com', 2, 2, 2500),
        (3, 'Petro Melnyk', 'petro@it.com', 3, 3, 3000),
        (4, 'Maria Bondar', 'maria@it.com', 1, 1, 4200)
    ]
    cursor.executemany("INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?)", employees)

    conn.commit()
    print("✅ Дані успішно додано (Крок 2)")


def execute_select_queries(conn):
    cursor = conn.cursor()
    print("\n--- Результати SELECT запитів (Крок 3) ---")

    print("\n[Запит 1] Працівники з зарплатою більше 3000:")
    cursor.execute("SELECT full_name, salary_usd FROM employees WHERE salary_usd > 3000")
    rows = cursor.fetchall()
    for row in rows:
        print(f" - {row[0]}: ${row[1]}")

    print("\n[Запит 2] Працівники та їх відділи:")
    query = """
            SELECT e.full_name, d.name
            FROM employees e
                     JOIN departments d ON e.dept_id = d.dept_id \
            """
    cursor.execute(query)
    rows = cursor.fetchall()
    for row in rows:
        print(f" - {row[0]} працює у {row[1]}")


def update_data(conn):
    cursor = conn.cursor()

    print("\n--- Оновлення даних (Крок 4) ---")
    print("Піднімаємо зарплату Івану Козаку на 500$...")

    update_query = "UPDATE employees SET salary_usd = salary_usd + 500 WHERE full_name = 'Ivan Kozak'"
    cursor.execute(update_query)
    conn.commit()
    print("✅ Дані оновлено.")


def check_update(conn):
    cursor = conn.cursor()
    print("\nПеревірка після UPDATE (Крок 5)")

    cursor.execute("SELECT full_name, salary_usd FROM employees WHERE full_name = 'Ivan Kozak'")
    row = cursor.fetchone()
    print(f"Нова зарплата Івана: ${row[1]} (була 4000)")


if __name__ == "__main__":
    connection = create_connection()

    if connection:
        create_tables(connection)
        insert_data(connection)
        execute_select_queries(connection)
        update_data(connection)
        check_update(connection)

        connection.close()
        print("\n🏁 Роботу завершено успішно!")