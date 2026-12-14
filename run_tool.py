# run_tool.py

from processor import clean_text, build_summary

# Input data
raw_names = ["  bhavya  ", " aswini ", " priya "]

# Process data using functions
cleaned_names = [clean_text(name) for name in raw_names]

# Build summary
result = build_summary(cleaned_names)

# Print results near the main entry point
if __name__ == "__main__":
    print("Cleaned Names:", cleaned_names)
    print("Summary:", result)