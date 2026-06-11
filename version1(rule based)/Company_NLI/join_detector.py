def detect_join(question):

    q = question.lower()

    # Employee + Department

    if "department name" in q:
        return "employee_department"

    if "department names" in q:
        return "employee_department"

    if "employees with department" in q:
        return "employee_department"

    if "employee and department" in q:
        return "employee_department"

    # Department Head

    if "department head" in q:
        return "department_head"

    # Employee Manager

    if "manager" in q:
        return "employee_manager"
    
    if "department heads" in q:
        return "department_head"

    if "show department heads" in q:
        return "department_head"

    if "list department heads" in q:
        return "department_head"

    return None