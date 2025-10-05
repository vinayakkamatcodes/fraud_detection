# Start with an official, lightweight Python image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install the Python libraries
RUN pip install -r requirements.txt

# Copy all of our project files (app.py, model files, etc.) into the container
COPY . .

# Tell Docker what command to run when the container starts
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]