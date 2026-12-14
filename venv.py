# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Check Python version
python --version

# Check Python location
where.exe python

# Check pip location
python -m pip --version

# Install a package after activation
python -m pip install requests