# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install only the package used by the project
python -m pip install requests

# Run your Python program
python run_tool.py

# Generate requirements.txt
python -m pip freeze > requirements.txt

# Display requirements.txt
type requirements.txt