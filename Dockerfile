# Use a lightweight Python base image
FROM python:3.11-slim

# Install system-level dependencies (FFmpeg is required for MoviePy)
RUN apt-get update && \
    apt-get install -y ffmpeg && \
    apt-get clean

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file and install Python libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your actual script into the container
COPY autotube.py .

# Create a directory for the output video
RUN mkdir output

# Command to run the script when the container starts
CMD ["python", "autotube.py"]