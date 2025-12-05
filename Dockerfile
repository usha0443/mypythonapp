# Use the official Python image
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the app file into the container
COPY app.py .

# Install psycopg2-binary
RUN pip install psycopg2-binary

# Command to run the app
CMD ["python", "app.py"]

