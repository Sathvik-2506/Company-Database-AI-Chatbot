import re

from employee_loader import get_employee_names


def extract_entities(question):

    entities = {}

    q = question.lower()

    # ---------------------
    # AGE
    # ---------------------

    age_match = re.search(
    r'(older than|younger than|above|below|greater than|less than)\s+(\d+)',
    q
    )

    if age_match:

        entities["age"] = int(
        age_match.group(2)
        )
    # ---------------------
    # SALARY
    # ---------------------

    salary_match = re.search(
        r'(\d+)',
        q
    )

    if salary_match:

        entities["salary"] = int(
            salary_match.group(1)
        )

    # ---------------------
    # DEPARTMENT
    # ---------------------

    dept_match = re.search(
        r'department (\d+)',
        q
    )

    if dept_match:

        entities["department"] = int(
            dept_match.group(1)
        )

    # ---------------------
    # REPORTING
    # ---------------------

    report_match = re.search(
        r'reports? to ([a-zA-Z0-9]+)',
        q
    )

    if report_match:

        entities["reports_to"] = (
            report_match.group(1)
        )

    # ---------------------
    # DYNAMIC EMPLOYEE NAME
    # ---------------------

    employee_names = get_employee_names()

    for name in employee_names:

        if name in q:

            entities["name"] = (
                name.title()
            )

            break

    return entities