def detect_aggregate(question):

    q = question.lower()

    if "count" in q:
        return "COUNT"

    if "average" in q:
        return "AVG"

    if "avg" in q:
        return "AVG"

    if "maximum" in q:
        return "MAX"

    if "max" in q:
        return "MAX"

    if "highest" in q:
        return "MAX"

    if "minimum" in q:
        return "MIN"

    if "min" in q:
        return "MIN"

    if "lowest" in q:
        return "MIN"

    if "total" in q:
        return "SUM"

    if "sum" in q:
        return "SUM"

    return None