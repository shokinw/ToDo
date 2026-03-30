# Use Python base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy your files
COPY sticky_todo.py todo_data.json ./

# Install dependencies (Tkinter for GUI)
RUN apt-get update && apt-get install -y python3-tk && rm -rf /var/lib/apt/lists/*

# Command to run the app
CMD ["python3", "sticky_todo.py"]