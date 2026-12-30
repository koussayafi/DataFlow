
# Python official image
FROM python:3.12-slim

# Working directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY scripts/ ./scripts/
COPY data/raw/ ./data/raw/

# Execute ETL pipeline
CMD ["python", "scripts/main.py"]
