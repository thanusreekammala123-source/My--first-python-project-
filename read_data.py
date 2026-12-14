import csv
import json

# Read TXT file
with open("users.txt", "r") as file:
    text_data = file.read()
    print("TXT Data:")
    print(text_data)

# Read CSV file
with open("users.csv", "r") as file:
    csv_data = csv.DictReader(file)
    print("\nCSV Data:")
    for row in csv_data:
        print(row)

# Read JSON file
with open("users.json", "r") as file:
    json_data = json.load(file)
    print("\nJSON Data:")
    print(json_data)