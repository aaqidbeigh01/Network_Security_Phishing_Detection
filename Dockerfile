FROM python:3.10-slim

WORKDIR /app

# Copy files and install requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app
COPY . .

CMD ["python", "app.py"]