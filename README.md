# 🍔 Zwigato Backend

A **Food Ordering REST API** built with **FastAPI** and **PostgreSQL**.

Zwigato is a backend project that demonstrates how a food delivery application can handle authentication, restaurants, menus, carts, orders, reviews, favorites, notifications, and other common backend operations.

---

## 📖 Overview

Zwigato Backend is a REST API created to practice and understand real-world backend development using FastAPI.

The project follows a layered architecture and uses common backend practices such as:

* REST API development
* Layered architecture
* Dependency injection
* Repository pattern
* Service layer
* JWT authentication
* Role-based authorization
* PostgreSQL database
* SQLAlchemy ORM
* Alembic migrations
* Nginx reverse proxy
* API rate limiting
* Logging and error handling

The project is mainly built for backend learning, portfolio development, and interview preparation.

---

# ✨ Features

## 🔐 Authentication & Authorization

* User Registration
* User Login
* JWT Authentication
* OAuth2 Password Flow
* Password Hashing using bcrypt
* Role-Based Access Control (RBAC)

Roles include:

* Admin
* Restaurant Owner
* Customer

---

## 🍽 Restaurant Management

* Create Restaurant
* Update Restaurant
* Delete Restaurant
* View Restaurant Details

---

## 📋 Menu Management

* Menu Categories
* Menu Items
* Restaurant-specific Menus

---

## 🛒 Cart Management

* Add Items to Cart
* Update Quantity
* Remove Items
* Clear Cart

---

## 📦 Order Management

* Place Order
* Customer Order History
* Restaurant Order Dashboard
* Accept / Reject Orders
* Update Order Status

Order workflow:

```text
Pending
   ↓
Accepted
   ↓
Preparing
   ↓
Ready
   ↓
Out for Delivery
   ↓
Delivered
```

Orders can also be cancelled when required.

---

## ⭐ Reviews

* Add Review
* Update Review
* Delete Review

---

## ❤️ Favorites

* Add Favorite Restaurant
* Remove Favorite Restaurant
* View Favorite Restaurants

---

## 🔔 Notifications

* New Order Notifications
* Order Status Updates
* Mark Notification as Read
* Delete Notification

---

# 🏗 Architecture

The project follows a layered architecture.

```text
Client
   │
   ▼
Nginx
   │
   ▼
FastAPI Routers
   │
   ▼
Service Layer
   │
   ▼
Repository Layer
   │
   ▼
SQLAlchemy ORM
   │
   ▼
PostgreSQL Database
```

Each layer has a separate responsibility, which helps keep the application easier to maintain, test, and extend.

---

# 🌐 Nginx

Nginx is used as a reverse proxy in front of the FastAPI application.

Request flow:

```text
Client
   │
   ▼
Nginx :80
   │
   ▼
FastAPI :8000
```

Nginx configuration currently covers:

* Reverse Proxy
* Proxy Headers
* Access Logs
* Error Logs
* API Rate Limiting
* Authentication Rate Limiting
* Custom HTTP 429 Response
* Proxy Timeouts
* HTTP/1.1 Proxying

Example:

```text
http://localhost/docs
        │
        ▼
      Nginx
        │
        ▼
http://127.0.0.1:8000/docs
```

---

# 🛠 Tech Stack

| Category           | Technology         |
| ------------------ | ------------------ |
| Language           | Python 3.13        |
| Framework          | FastAPI            |
| Database           | PostgreSQL         |
| ORM                | SQLAlchemy         |
| Database Migration | Alembic            |
| Validation         | Pydantic           |
| Authentication     | JWT + OAuth2       |
| Password Hashing   | Passlib / bcrypt   |
| Reverse Proxy      | Nginx              |
| API Documentation  | Swagger UI / ReDoc |
| Version Control    | Git & GitHub       |

---

# 📂 Project Structure

```text
Zwigato/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   └── utils/
│
├── migrations/
├── logs/
├── nginx/
│   └── nginx.conf
│
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

> The exact structure may change as new features are added.

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/divit-dogar/Zwigato-.git
cd Zwigato-
```

---

## 2. Create Virtual Environment

```bash
python -m venv .venv
```

---

## 3. Activate Virtual Environment

### Windows CMD

```cmd
.venv\Scripts\activate
```

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### Git Bash

```bash
source .venv/Scripts/activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

Example:

```env
APP_NAME=Zwigato
APP_VERSION=1.0.0
DEBUG=True

HOST=127.0.0.1
PORT=8000

DATABASE_URL=postgresql://username:password@localhost:5432/zwigato

SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

LOG_LEVEL=INFO
```

Do not commit the real `.env` file to GitHub.

Use `.env.example` to show which variables are required without exposing secrets.

---

# 🗄 Database Migration

Run the available Alembic migrations:

```bash
alembic upgrade head
```

To create a new migration:

```bash
alembic revision --autogenerate -m "migration message"
```

Then apply it:

```bash
alembic upgrade head
```

---

# ▶️ Run the Application

Start FastAPI using:

```bash
uvicorn app.main:app --reload
```

Application:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

# 🌐 Run Through Nginx

When FastAPI and Nginx are both running:

```text
http://localhost
```

Swagger through Nginx:

```text
http://localhost/docs
```

Request flow:

```text
Browser
   ↓
Nginx :80
   ↓
FastAPI :8000
   ↓
PostgreSQL
```

---

# 📌 API Modules

The backend currently contains or is designed around the following modules:

* Authentication
* Users
* Restaurants
* Menu Categories
* Menu Items
* Cart
* Orders
* Restaurant Orders
* Reviews
* Favorites
* Notifications

---

# 🔒 Security

The backend includes security-related features such as:

* Password Hashing
* JWT Access Tokens
* OAuth2 Authentication
* Role-Based Authorization
* Nginx Rate Limiting
* Authentication Endpoint Rate Limiting

Sensitive values such as database credentials and secret keys are stored using environment variables.

---

# 🚀 Future Improvements

Planned improvements include:

* Redis Caching
* Docker Support
* Payment Gateway Integration
* Email Notifications
* WebSocket Notifications
* Unit Tests
* Integration Tests
* CI/CD Pipeline
* HTTPS / SSL
* Nginx Load Balancing
* Cloud Deployment

---

# 👨‍💻 Author

**Dayanand Dogar**

Backend Developer

### Skills Used

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* REST APIs
* JWT Authentication
* Nginx
* Git & GitHub

GitHub Repository:

```text
https://github.com/divit-dogar/Zwigato-.git
```

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.
