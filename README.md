<<<<<<< HEAD
=======
# 🍔 Zwigato Backend

A Food Ordering REST API built with **FastAPI** and **PostgreSQL**.
The project follows a layered backend architecture and includes authentication, restaurant management, menu management, cart, orders, reviews, favorites, and notifications.

---

## 📖 Overview

Zwigato Backend is a REST API created to understand how a real food-delivery backend works.

The project follows common backend development practices such as:

* Layered architecture
* Dependency injection
* Repository pattern
* Service layer
* JWT authentication
* Role-based authorization
* Database migrations using Alembic
* Nginx reverse proxy
* Logging
* Rate limiting

The project is mainly built for learning, backend practice, portfolio development, and interview preparation.

---

# ✨ Features

## 🔐 Authentication & Authorization

* User registration
* User login
* JWT authentication
* OAuth2 password flow
* Password hashing using bcrypt
* Role-Based Access Control (RBAC)

Roles:

* Admin
* Restaurant Owner
* Customer

---

## 🍽 Restaurant Management

* Create restaurant
* Update restaurant
* Delete restaurant
* View restaurant details

---

## 📋 Menu Management

* Menu categories
* Menu items
* Restaurant-specific menus

---

## 🛒 Cart Management

* Add items to cart
* Update item quantity
* Remove items
* Clear cart

---

## 📦 Order Management

* Place order
* View customer order history
* Restaurant order dashboard
* Accept or reject orders
* Update order status

Order status workflow:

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

* Add review
* Update review
* Delete review

---

## ❤️ Favorites

* Add favorite restaurant
* Remove favorite restaurant
* View favorite restaurants

---

## 🔔 Notifications

* New order notifications
* Order status updates
* Mark notification as read
* Delete notification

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
PostgreSQL Database
```

Each layer has a separate responsibility, which makes the application easier to maintain and extend.

---

# 🌐 Nginx

Nginx is used in front of the FastAPI application as a reverse proxy.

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

Currently learned/configured Nginx concepts include:

* Reverse proxy
* Proxy headers
* Access logs
* Error logs
* General API rate limiting
* Authentication endpoint rate limiting
* HTTP 429 handling
* Proxy timeouts
* HTTP/1.1 proxying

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
├── logs/
├── requirements.txt
├── README.md
└── .env.example
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/divit-dogar/Zwigato-.git
cd Zwigato-
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

---

## Activate Virtual Environment

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### Windows CMD

```cmd
.venv\Scripts\activate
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

## Install Dependencies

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

REDIS_HOST=localhost
REDIS_PORT=6379

LOG_LEVEL=INFO
```

Do not commit the real `.env` file to GitHub.

---

# 🗄 Database Migration

Run all available Alembic migrations:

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

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

When Nginx is running, Swagger can also be accessed through:

```text
http://localhost/docs
```

---

# 📌 API Modules

Current application modules include:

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

Some features that can be added in the future:

* Docker support
* Redis caching
* Payment gateway integration
* Email notifications
* WebSocket notifications
* More unit and integration tests
* CI/CD pipeline
* HTTPS / SSL configuration
* Nginx load balancing
* Cloud deployment

---

# 👨‍💻 Author

**Dayanand Dogar**

Backend Developer

### Skills

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* REST APIs
* JWT Authentication
* Nginx

GitHub Repository:

```text
https://github.com/divit-dogar/Zwigato-.git
```

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.
>>>>>>> 585f97c (docs: add README and environment example)
