# NameFlow-Docker-MySQL
<img width="1365" height="684" alt="Image-1-1" src="https://github.com/user-attachments/assets/4faf6f59-8bf5-4fa8-985b-121f612ede16" />

A beginner-friendly hands-on Docker project where I built a simple Flask CRUD application integrated with MySQL to understand Docker fundamentals through practical implementation.

## 📌 About This Project

During my Docker learning journey, I wanted to understand how Docker containers actually work in a real-world application rather than just learning theoretical concepts.

So, I created this small Flask application integrated with MySQL.

The main objective was to understand how an application runs inside an isolated container, how two separate containers communicate with each other, how Docker networking works, and how database data can be preserved using Docker volumes.

Instead of running everything inside a single container, I separated the Flask application and MySQL database into two independent containers.

## 🎯 What I Wanted to Learn

Through this project, I explored the following Docker concepts step by step:

1. **Docker Containers & Isolation**

   - Understood what containers are and how they work.
   - Ran the Flask application inside its own container.
   - Learned how container isolation works.

2. **Running Multiple Containers**

   - Created separate containers for Flask and MySQL.
   - Understood why applications and databases should run independently.

3. **Docker Networking**

   - Created a custom Docker network.
   - Connected the Flask and MySQL containers.
   - Understood how containers communicate with each other using container names.

4. **Docker Volumes & Persistent Storage**

   - Created a Docker volume for MySQL data.
   - Mounted the volume to the MySQL container.
   - Verified that database data persists even after removing and recreating containers.

5. **Database Integration**

   - Connected the Flask application with MySQL.
   - Implemented CRUD operations.
   - Verified application data directly inside the MySQL database.

## 🏗️ Project Architecture

```text
             User / Browser
                    |
                    |
              Flask App
              (Port 5000)
                    |
                    |
             Docker Network
                    |
                    |
              MySQL Database
              (Port 3306)
                    |
                    |
              Docker Volume
                    |
                    |
             Persistent Data
```

### Container Architecture

| Container       | Responsibility                           |
| --------------- | ---------------------------------------- |
| Flask Container | Runs the Python Flask application        |
| MySQL Container | Stores application data                  |
| Docker Network  | Enables communication between containers |
| Docker Volume   | Persists MySQL database data             |

## 🛠️ Technologies Used

- Python
- Flask
- MySQL
- Docker
- Docker Networking
- Docker Volumes
- HTML / CSS

## ⚙️ How I Implemented This Project

### Step 1: Created a Simple Flask Application

First, I developed a basic Flask application with a simple user interface.

The application allows users to perform basic CRUD operations:

- Create new records.
- Read existing records.
- Update existing records.
- Delete records.

### Step 2: Containerized the Flask Application

After creating the Flask application, I created a Dockerfile and built a Docker image.

I ran the Flask application inside an isolated Docker container.

**What I learned:**

- How to write a Dockerfile.
- How to build a Docker image.
- How to run a container.
- How port mapping works.
- How to access an application running inside a container.

### Step 3: Created a Separate MySQL Container

Next, I created a separate MySQL container instead of installing the database inside the Flask container.

I configured the required MySQL environment variables and database settings.

**What I learned:**

- How to run MySQL using Docker.
- How environment variables configure containers.
- How to manage multiple independent containers.

### Step 4: Configured Docker Networking
<img width="1224" height="194" alt="image" src="https://github.com/user-attachments/assets/3efa898b-d76c-4b7d-b984-d4ebe9fe845e" />

Initially, the Flask application and MySQL database were running in separate containers.

To enable communication between them, I created a custom Docker network and connected both containers to it.

I configured Flask to connect to MySQL using the MySQL container name.

**What I learned:**

- Types of Docker Network.
- Docker bridge networking.
- Custom Docker networks.
- Container-to-container communication.
- Docker DNS and container name resolution.

### Step 5: Implemented Docker Volume
<img width="1233" height="174" alt="image" src="https://github.com/user-attachments/assets/6cdff923-43ed-4ba3-a6bc-d3af98f7ae5b" />

After configuring networking, I focused on database persistence.

I created a Docker volume and attached it to the MySQL container to store database files outside the container's writable layer.

I tested the persistence by removing and recreating the MySQL container.

**What I learned:**

- Docker volumes.
- Persistent storage.
- Volume mounting.
- Difference between container lifecycle and persistent data.

### Step 6: Verified Database Operations
<img width="1365" height="599" alt="image" src="https://github.com/user-attachments/assets/7d8b0ccd-70b6-446a-8238-527dce6a082b" />
<img width="1365" height="496" alt="image" src="https://github.com/user-attachments/assets/f5648e6c-027f-48ab-a19a-c0cec10b5575" />

Finally, I tested the Flask application and verified that all CRUD operations were working correctly.

I also connected to the MySQL container and checked the records directly inside the database.

**What I learned:**

- How Flask communicates with MySQL.
- How application data is inserted into the database.
- How to inspect database records.
- How to verify persistent data.

## 📚 Key Docker Commands Practiced

Some of the important Docker commands I practiced during this project:

| Command                 | Purpose                             |
| ----------------------- | ----------------------------------- |
| `docker build`          | Build a Docker image                |
| `docker images`         | List Docker images                  |
| `docker run`            | Create and run a container          |
| `docker ps`             | List running containers             |
| `docker logs`           | Check container logs                |
| `docker exec`           | Execute commands inside a container |
| `docker network create` | Create a Docker network             |
| `docker network ls`     | List Docker networks                |
| `docker volume create`  | Create a Docker volume              |
| `docker volume ls`      | List Docker volumes                 |
| `docker inspect`        | Inspect Docker resources            |

## 💡 Key Learnings

By completing this project, I gained practical experience with:

- Understanding Docker container isolation.
- Running multiple application containers independently.
- Connecting containers through custom Docker networking.
- Implementing persistent storage using Docker volumes.
- Integrating a Flask application with a MySQL database.
- Understanding how application and database containers communicate.
- Troubleshooting container and database connectivity.

## 🚀 Project Goal

This project is part of my hands-on DevOps learning journey.

My goal was not just to run an application using Docker, but to understand the concepts behind containerization, networking, and persistent storage through practical implementation.

**Learning by doing! Building small projects to understand real-world DevOps concepts.**

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.
