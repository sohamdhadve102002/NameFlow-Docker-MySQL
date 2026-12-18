FROM python:3.14-slim

WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

#install app dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .    

# Run This Project On The 5000 Port
EXPOSE 5000

# Run The Project 
CMD ["python", "app.py"]


