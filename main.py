import json
import csv
import os

def read_students(filename):
    with open(filename, "r") as file:
        data = json.load(file)
    return data

def calculate_average(marks):
    return sum(marks) / len(marks)

def process_students(students):
    results = []

    for student in students:
        average = calculate_average(student["marks"])

        result = {
            "name": student["name"],
            "topic": student["topic"],
            "average": round(average, 2),
            "result": "Pass" if average >= 50 else "Fail"
        }

        results.append(result)

    return results

def save_output(results, filename):
    with open(filename, "w") as file:
        json.dump(results, file, indent=4)

def main():
    input_file = "input/students.json"
    output_file = "output.json"

    try:
        students = read_students(input_file)
        results = process_students(students)
        save_output(results, output_file)

        print("Student Data Processed Successfully!")
        for student in results:
            print(
                "Name:", student["name"],
                "| Average:", student["average"],
                "| Result:", student["result"]
            )

        print("Output saved to:", output_file)

    except (FileNotFoundError, KeyError, ValueError, TypeError) as error:
        print("Error:", error)

if __name__ == "__main__":
    main()