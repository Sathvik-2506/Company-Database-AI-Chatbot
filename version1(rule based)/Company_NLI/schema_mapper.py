from schema import SCHEMA

def identify_column(question):

    q = question.lower()

    # Explicit mappings first

    if "salary" in q:
        return "employee", "Salary"

    if "age" in q:
        return "employee", "Age"

    if "department head" in q:
        return "department", "Department_head"

    if "department name" in q:
        return "department", "Dept_name"

    # Then schema search

    for table in SCHEMA:

        for column in SCHEMA[table]:

            if column.lower() in q:
                return table, column

    # Table-only detection

    if "employee" in q:
        return "employee", None

    if "department" in q:
        return "department", None

    if "manager" in q:
        return "manager", None

    return None, None