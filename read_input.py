import json
import csv

# Read JSON file
with open("input/users.json", "r") as file:
    json_data = json.load(file)

# Convert JSON contents into dictionary
data = dict(json_data)

print("JSON Data:")
print("Name:", data["name"])
print("Topic:", data["topic"])

# Read CSV file
with open("input/users.csv", "r") as file:
    reader = csv.DictReader(file)
    csv_data = [dict(row) for row in reader]

print("\nCSV Data:")
print("First Name:", csv_data[0]["name"])
print("First Topic:", csv_data[0]["topic"])