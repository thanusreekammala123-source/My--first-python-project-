# run_tool.py

from processor import get_result

def main():
    marks = [85, 90, 78, 92, 88]

    result = get_result(marks)

    print("Student Marks:", marks)
    print("Total Marks:", result["total"])
    print("Average Marks:", result["average"])


if __name__ == "__main__":
    main()