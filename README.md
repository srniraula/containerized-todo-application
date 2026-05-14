# Multi-Container Todo Application

A modern, containerized Todo application demonstrating Docker Compose with a three-tier architecture: **Frontend (Apache)**, **Backend (FastAPI)**, and **Database (MySQL)**.

---

## 📋 Project Overview

This project showcases best practices in containerization and microservices architecture by running independent services in separate Docker containers orchestrated with Docker Compose. Each service is independently deployable and can be scaled or updated without affecting others.

### Key Features
- ✅ Frontend: Static HTML/CSS/JavaScript served via Apache httpd
- ✅ Backend: RESTful API built with FastAPI
- ✅ Database: MySQL for persistent data storage
- ✅ Health Checks: Ensures all services are ready before startup
- ✅ Environment Variables: Configurable without code changes
- ✅ Volume Persistence: Data survives container restarts

---

## 📁 Project Structure

```
multi-container-app/
│
├── frontend/
│   ├── Dockerfile              # Container config for frontend
│   ├── index.html              # Main HTML page
│   ├── style.css               # Styling (separated from HTML)
│   ├── script.js               # JavaScript logic (separated from HTML)
│   └── public/                 # Static assets directory
│
├── backend/
│   ├── Dockerfile              # Container config for backend
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt         # Python dependencies
│   └── main-file-explanation.md # Backend documentation
│
├── db/
│   └── (Database volume mounted here)
│
├── docker-compose.yml          # Orchestration configuration
├── README.md                   # This file
└── sql-data/                   # Persistent MySQL data volume
```

---

## 🚀 Getting Started

### Prerequisites

Before running this project, ensure you have installed:

- **Docker** - [Install Docker](https://docs.docker.com/get-docker/)
- **Docker Compose** - [Install Docker Compose](https://docs.docker.com/compose/install/)
- **Git** (optional, for cloning the repository)

Verify installation:
```bash
docker --version
docker compose --version
```

### Installation & Setup

1. **Clone or download the repository:**
   ```bash
   git clone <repository-url>
   cd multi-container-app
   ```

2. **Build and start all containers:**
   ```bash
   docker compose up -d --build
   ```

   This command:
   - Builds Docker images for frontend and backend
   - Pulls MySQL 8.0 image
   - Starts all three services
   - `-d` runs in background (detached mode)
   - `--build` rebuilds images if files changed

3. **Verify all services are running:**
   ```bash
   docker compose ps
   ```

   Expected output:
   ```
   NAME       COMMAND                  SERVICE      STATUS      PORTS
   frontend   httpd-foreground         frontend     Up          0.0.0.0:80->80/tcp
   backend    uvicorn main:app --host  backend      Up          0.0.0.0:8070->8000/tcp
   mysql      docker-entrypoint.sh     mysql        Up (healthy)  0.0.0.0:3306->3306/tcp
   ```

4. **Check logs (optional):**
   ```bash
   docker compose logs -f              # All services
   docker compose logs -f backend      # Backend only
   docker compose logs -f mysql        # Database only
   ```

---

## 🌐 Accessing the Application

Once all containers are running:

- **Frontend (Todo App)**: [http://localhost](http://localhost)
- **Backend API**: [http://localhost:8070](http://localhost:8070)
- **MySQL Database**: `localhost:3306`
  - Username: `root`
  - Password: `root@123`
  - Database: `tododb`

---

## 🔧 Common Commands

### Start the application
```bash
docker compose up -d --build
```

### Stop all containers
```bash
docker compose down
```

### Remove containers and volumes (clean slate)
```bash
docker compose down -v
```

### View real-time logs
```bash
docker compose logs -f
```

### Restart a specific service
```bash
docker compose restart backend
```

### Execute command in a container
```bash
docker compose exec backend python -c "import sys; print(sys.version)"
docker compose exec mysql mysql -u root -p"root@123" -e "SHOW DATABASES;"
```

---

## 📸 Output / Demo

### Todo Application Screenshot
![Todo App Screenshot](./images/image1.png)
![Database screenshot](./images/image2.png)

The frontend displays:
- **Todo counter** showing Total, Done, and Remaining items
- **Input field** to add new todos
- **Todo list** with checkbox and delete functionality
- **Status messages** for user feedback

---

## 🔌 Environment Configuration

Edit `docker-compose.yml` to customize:

```yaml
environment:
  DB_HOST: mysql           # Service name (don't change)
  DB_USER: root            # MySQL root user
  DB_PASSWORD: root@123    # MySQL root password
  DB_NAME: tododb          # Database name
```

---

