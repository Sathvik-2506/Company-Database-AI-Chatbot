import mysql.connector


def get_employee_names():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="user123",
        database="Company"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT Name FROM employee"
    )

    rows = cursor.fetchall()

    names = []

    for row in rows:

        if row[0]:

            names.append(
                row[0].lower()
            )

    conn.close()

    return names