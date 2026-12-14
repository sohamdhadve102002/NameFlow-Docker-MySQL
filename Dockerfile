FROM python:3.14-slim

WORKDIR /app

# install required packages for system
RUN apt-get update \ 
&& apt-get upgrade -y \
&& apt-get install -y gcc default-libmysqlclient-dev pkg-config \
&& rm -rf /var/lib/apt/lists/*

# Copy the requirements file into the container
COPY requirements.txt .

#install app dependencies
RUN pip install mysqlclient
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .    

#specify the command to run the application
CMD ["python", "app.py"]