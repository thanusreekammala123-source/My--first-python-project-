# processor.py

def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return sum(marks) / len(marks)


def get_result(marks):
    total = calculate_total(marks)
    average = calculate_average(marks)

    return {
        "total": total,
        "average": average
    }