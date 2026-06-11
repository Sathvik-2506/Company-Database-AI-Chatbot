import re

def extract_filter(question):

    q = question.lower()

    number = re.search(r'(\d+)', q)

    if not number:
        return None

    value = number.group(1)

    if "above" in q:
        operator = ">"

    elif "greater than" in q:
        operator = ">"

    elif "more than" in q:
        operator = ">"

    elif "older than" in q:
        operator = ">"

    elif "higher than" in q:
        operator = ">"

    elif "less than" in q:
        operator = "<"

    elif "below" in q:
        operator = "<"

    elif "younger than" in q:
        operator = "<"

    elif "lower than" in q:
        operator = "<"

    else:
        operator = "="

    return operator, value