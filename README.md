#  Zwigato Backend

A production-ready **Food Ordering REST API** built with **FastAPI** using clean architecture principles. The project provides secure authentication, restaurant management, menu management, cart, order processing, reviews, favorites, and notifications with PostgreSQL as the database.

---

## 📖 Overview

Zwigato Backend is a scalable REST API that simulates the backend of a modern food delivery platform. It follows industry-standard backend practices including layered architecture, dependency injection, repository pattern, JWT authentication, and Alembic database migrations.

The project is designed for learning, portfolio building, and interview preparation.

---

# ✨ Features

### 🔐 Authentication & Authorization

* JWT Authentication
* OAuth2 Password Flow
* Password Hashing using bcrypt
* Role-Based Access Control (RBAC)

  * Admin
  * Restaurant Owner
  * Customer

### 🍽 Restaurant Management

* Create Restaurant
* Update Restaurant
* Delete Restaurant
* View Restaurant Details

### 📋 Menu Management

* Menu Categories
* Menu Items
* Restaurant-specific Menus

### 🛒 Cart Management

* Add Items to Cart
* Update Quantity
* Remove Items
* Clear Cart

### 📦 Order Management

* Place Order
* Customer Order History
* Restaurant Order Dashboard
* Accept / Reject Orders
* Order Status Workflow

  * Pending
  * Accepted
  * Preparing
  * Ready
  * Out for Delivery
  * Delivered
  * Cancelled

### ⭐ Reviews

* Add Review
* Update Review
* Delete Review

### ❤️ Favorites

* Add Favorite Restaurant
* Remove Favorite
* View Favorite Restaurants

### 🔔 Notifications

* New Order Notification
* Order Status Updates
* Mark Notification as Read
* Delete Notification

---

# 🏗 Architecture

The project follows a layered architecture to improve maintainability and scalability.

```text
Client
   │
   ▼
API Endpoints (Routers)
   │
   ▼
Service Layer
   │
   ▼
Repository Layer
   │
   ▼
PostgreSQL Database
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
| Password Hashing   | Passlib (bcrypt)   |
| API Documentation  | Swagger UI / ReDoc |
| Testing            | Pytest             |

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
├── uploads/
├── logs/
├── requirements.txt
├── README.md
└── .env.example
```

---

# ⚙️ Installation

### Clone Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Zwigato
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
APP_NAME=Zwigato
APP_VERSION=1.0.0
DEBUG=True

HOST=127.0.0.1
PORT=8000

DATABASE_URL=postgresql://postgres:dogar2003@localhost:5432/zwigato

SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

REDIS_HOST=localhost
REDIS_PORT=6379

LOG_LEVEL=INFO
```

---

# 🗄 Database Migration

Run all migrations:

```bash
alembic upgrade head
```

---

# ▶️ Run the Application

```bash
uvicorn app.main:app --reload
```

Application:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

# 📌 API Modules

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

# 🚀 Future Improvements

* Docker Support
* Redis Caching
* Payment Gateway Integration
* Email Notifications
* WebSocket Notifications
* Unit & Integration Tests
* CI/CD Pipeline
* Cloud Deployment

---

# 👨‍💻 Author

**Dayanand Dogar**

Backend Developer

**Skills**

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* REST APIs
* JWT Authentication

GitHub Repository:

`<YOUR_GITHUB_REPOSITORY_URL>`

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.
