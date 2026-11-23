# Smart Inventory Management API

A RESTful Inventory Management API built with **Python and FastAPI** to manage inventory operations efficiently. The project focuses on API development, CRUD operations, and Docker-based deployment.


## 🚀 Features

- Create inventory records
- Retrieve inventory data
- Update existing inventory records
- Delete inventory records
- RESTful API architecture
- Automatic API documentation with Swagger UI
- Docker support for containerization
- 

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** FastAPI
- **Server:** Uvicorn
- **Containerization:** Docker
- **API Testing:** Swagger UI

## 📁 Project Structure

```text
inventory-management-api/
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

*Note: Adjust the structure above to match your actual project files.*

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/binarylaiba/Smart-Inventory-Management-API.git
```

### 2. Navigate to the project

```bash
cd Smart-Inventory-Management-API
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
uvicorn app. main: app --reload
```

## 📚 API Documentation

Once the application is running, access the interactive API documentation:

**Swagger UI:**

http://127.0.0.1:8000/docs

**ReDoc:**

http://127.0.0.1:8000/redoc

## 🐳 Run with Docker

Build the Docker image:

```bash
docker build -t inventory-management-api
```

Run the container:

```bash
docker run -p 8000:8000 inventory-management-api
```

Access the API at:

http://localhost:8000

## 🎯 Project Objective

The goal of this project is to develop practical backend development skills by building a RESTful API, implementing CRUD functionality, and learning containerization using Docker.

## 👩‍💻 Author

**Laiba Mushtaq**

- GitHub: https://github.com/binarylaiba

---

⭐ If you find this project useful, consider giving it a star!
