import json
from pathlib import Path

def read_input():
    with open("input/students.json", "r") as file:
        return json.load(file)

def calculate_average(marks):
    return sum(marks) / len(marks)

def process_students(students):
    results = []

    for student in students:
        average = calculate_average(student["marks"])

        results.append({
            "name": student["name"],
            "topic": student["topic"],
            "average": round(average, 2),
            "result": "Pass" if average >= 50 else "Fail"
        })

    return results

def save_output(results):
    with open("output.json", "w") as file:
        json.dump(results, file, indent=4)

def main():
    try:
        students = read_input()
        results = process_students(students)
        save_output(results)

        print("Student Data Processed Successfully!")

        for student in results:
            print("Name:", student["name"])
            print("Topic:", student["topic"])
            print("Average:", student["average"])
            print("Result:", student["result"])
            print()

        print("Output saved to output.json")

    except (FileNotFoundError, KeyError, ValueError, TypeError) as error:
        print("Error:", error)

if __name__ == "__main__":
    main()