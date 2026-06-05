# Use an official lightweight Python runtime
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /code

# Copy the requirements file and install dependencies
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy your local models and server code into the container
COPY ./models /code/models
COPY ./main.py /code/main.py

# Expose port 7860 (Hugging Face Spaces explicitly requires port 7860)
EXPOSE 7860

# Run the FastAPI server on startup
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]