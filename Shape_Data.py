# Shape Data - List Comprehension

students = [
    {"name": "Bhavya", "email": "bhavya@gmail.com", "topic": "Python"},
    {"name": "Aswini", "email": "aswini@gmail.com", "topic": "AI"},
    {"name": "Priya", "email": "", "topic": "Machine Learning"},
    {"name": "Sneha", "email": "sneha@gmail.com", "topic": "Data Science"},
    {"name": "Divya", "email": "", "topic": "Web Development"}
]

# Keep only rows that have an email
filtered_data = [item for item in students if item["email"]]

# Create a new payload with only name and topic
payload = [
    {"name": item["name"], "topic": item["topic"]}
    for item in filtered_data
]

# Print the payload
print("Final Payload:")
print(payload)