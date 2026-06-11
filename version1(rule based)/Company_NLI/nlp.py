from predict_intent import predict_intent

from entity_extractor import extract_entities

from schema_mapper import identify_column

from advanced_entity_extractor import extract_filter

from aggregate_mapper import detect_aggregate

from join_detector import detect_join


def generate_sql(question):

    question = question.lower()

    intent = predict_intent(question)

    table, column = identify_column(question)

    filter_data = extract_filter(question)

    aggregate = detect_aggregate(question)

    join_intent = detect_join(question)

    print("Intent:", intent)
    print("Table:", table)
    print("Column:", column)
    print("Filter:", filter_data)
    print("Aggregate:", aggregate)
    print("Join:", join_intent)

    # ==================================================
# JOIN QUERIES
# ==================================================

    if join_intent == "employee_department":

        return """
    SELECT
        e.Name,
        d.Dept_name

    FROM employee e

    INNER JOIN department d

    ON e.Dept_id = d.Dept_id
    """

    if join_intent == "department_head":return """
    SELECT
        Dept_name,
        Department_head
    FROM department
    """

    if join_intent == "employee_manager":return """
    SELECT

        e.Name AS Employee,

        m.Name AS Manager

    FROM employee e

    LEFT JOIN employee m

    ON e.Reports_To = m.Emp_id
    """
    # ==================================================
# ANALYTICAL QUERIES
# ==================================================

    if intent == "salary_percentage":

        entities = extract_entities(question)

        if "name" in entities:

            employee_name = entities["name"]

            return f"""
        SELECT

        Name,

        ROUND(
            Salary * 100 /
            (
                SELECT SUM(Salary)
                FROM employee
            ),
            2
        ) AS Salary_Percentage

        FROM employee

        WHERE Name = '{employee_name}'
        """

# ==================================================
# TOTAL SALARY
# ==================================================

    if intent == "total_salary":

        return """
    SELECT
        SUM(Salary) AS Total_Salary
    FROM employee
    """

# ==================================================
# AVERAGE SALARY
# ==================================================

    if intent == "average_salary":

        return """
    SELECT
        AVG(Salary) AS Average_Salary
    FROM employee
    """

# ==================================================
# MAXIMUM SALARY
# ==================================================

    if intent == "max_salary":

        return """
    SELECT
        MAX(Salary) AS Maximum_Salary
    FROM employee
    """

# ==================================================
# MINIMUM SALARY
# ==================================================

    if intent == "min_salary":return """
    SELECT
        MIN(Salary) AS Minimum_Salary
    FROM employee
    """
    
    # ==================================================
    # AGGREGATE QUERIES
    # ==================================================

    if aggregate and table and column:return f"""
        SELECT {aggregate}({column})
        FROM {table}
        """

    # ==================================================
    # DYNAMIC FILTER QUERIES
    # ==================================================

    if table and column and filter_data:

        operator, value = filter_data

        return f"""
        SELECT *
        FROM {table}
        WHERE {column} {operator} {value}
        """

    # ==================================================
    # INTENT BASED QUERIES
    # ==================================================

    if intent == "employee_list":

        return """
        SELECT *
        FROM employee
        """

    elif intent == "department_list":

        return """
        SELECT *
        FROM department
        """

    elif intent == "manager_list":

        return """
        SELECT *
        FROM manager
        """

    elif intent == "employee_count":

        return """
        SELECT COUNT(*) AS Total_Employees
        FROM employee
        """

    elif intent == "highest_salary":

        return """
        SELECT *
        FROM employee
        ORDER BY Salary DESC
        LIMIT 1
        """

    elif intent == "lowest_salary":

        return """
        SELECT *
        FROM employee
        ORDER BY Salary ASC
        LIMIT 1
        """

    elif intent == "employee_age_filter":

        entities = extract_entities(question)

        filter_data = extract_filter(question)

        if "age" in entities and filter_data:operator, value = filter_data

        return f"""
        SELECT *
        FROM employee
        WHERE Age {operator} {value}
        """

    elif intent == "employee_salary_filter":

        entities = extract_entities(question)

        if "salary" in entities:

            return f"""
            SELECT *
            FROM employee
            WHERE Salary > {entities['salary']}
            """

    elif intent == "employee_department_filter":

        entities = extract_entities(question)

        if "department" in entities:

            return f"""
            SELECT *
            FROM employee
            WHERE Dept_id = {entities['department']}
            """

    elif intent == "employee_reporting_filter":

        entities = extract_entities(question)

        if "reports_to" in entities:

            return f"""
            SELECT *
            FROM employee
            WHERE Reports_To = '{entities['reports_to']}'
            """

    elif intent == "employee_details":

        entities = extract_entities(question)

        if "name" in entities:

            employee_name = entities["name"]

            return f"""
            SELECT *
            FROM employee
            WHERE Name='{employee_name}'
            """
    elif intent == "out_of_scope":

        return None

    return None