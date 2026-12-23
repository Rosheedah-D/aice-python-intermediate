PASS_MARK = 50


def add_scores(scores):
    """Return the total of a list of scores."""
    return sum(scores)


def calculate_average(scores):
    """Return the average of a list of scores."""
    if not scores:
        return 0
    return add_scores(scores) / len(scores)


def check_result(score):
    """Return 'Pass' or 'Fail' based on the pass mark."""
    return "Pass" if score >= PASS_MARK else "Fail"

