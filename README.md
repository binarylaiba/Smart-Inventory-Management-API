# Smart Inventory Management API

A RESTful Inventory Management API built with **Python and FastAPI** to manage inventory records through structured API endpoints. This project demonstrates backend development fundamentals, CRUD operations, API documentation, and containerization using Docker.

## Features

- **Create Inventory Records:** Add new items to the inventory.
- **Retrieve Inventory Data:** Fetch inventory records through API endpoints.
- **Update Inventory Records:** Modify existing item information.
- **Delete Inventory Records:** Remove inventory entries.
- **RESTful API Design:** Organized endpoints following REST principles.
- **Interactive API Documentation:** Automatically generated documentation using Swagger UI and ReDoc.
- **Docker Support:** Containerize the application for consistent deployment.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend API framework |
| Uvicorn | ASGI server |
| Docker | Application containerization |
| Swagger UI | Interactive API testing |
| ReDoc | API documentation |

## Project Structure

```text
Smart-Inventory-Management-API/
│
├── app/
│   ├── main.py
│   ├── models/
│   ├── schemas/
│   └── routes/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```


## System Architecture

The application follows a layered API architecture:

- **Client Layer:** Sends HTTP requests to the API.
- **Server Layer:** Uvicorn handles incoming requests.
- **Application Layer:** FastAPI processes API requests.
- **Routing Layer:** Routes handle inventory CRUD operations.
- **Validation Layer:** Schemas validate request and response data.
- **Model Layer:** Defines inventory data structures.
- **Deployment Layer:** Docker containerizes the application.

### Architecture Diagram

```mermaid
flowchart TD
    A["Client / API Consumer"] --> B["Uvicorn ASGI Server"]
    C["Swagger UI / ReDoc"] --> B

    subgraph Docker["Docker Container"]
        B --> D["FastAPI Application"]
        D --> E["API Routes"]
        E --> F["Request Validation"]
        F --> G["Inventory Operations"]
        G --> H["Response"]
    end

    H --> A
    H --> C
    E -.-> I["Models"]
    F -.-> J["Schemas"]
```

*Note: The project structure may vary depending on the actual implementation.*

## Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/binarylaiba/Smart-Inventory-Management-API.git
```

### 2. Navigate to the Project Directory

```bash
cd Smart-Inventory-Management-API
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

Once the application is running, access:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Use Swagger UI to explore endpoints, send API requests, and test CRUD operations.

## Run with Docker

Make sure Docker is installed and running before executing these commands.

### 1. Build the Docker Image

```bash
docker build -t smart-inventory-api .
```

### 2. Run the Docker Container

```bash
docker run -p 8000:8000 smart-inventory-api
```

The API will be accessible at:

```text
http://localhost:8000
```

### Using Docker Compose

If a `docker-compose.yml` file is configured:

```bash
docker compose up --build
```

To stop the containers:

```bash
docker compose down
```

## Project Objective

This project was developed to strengthen practical backend development skills through building a RESTful API. It focuses on implementing CRUD operations, designing API endpoints, generating interactive documentation, and exploring Docker-based application deployment.

## Author

**Laiba Mushtaq**

- GitHub: [binarylaiba](https://github.com/binarylaiba)

---

If you find this project useful, consider giving it a ⭐ on GitHub!
