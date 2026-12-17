FROM python:3.14-slim

WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

#install app dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .    

EXPOSE 5000
