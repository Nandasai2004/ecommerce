# ShopNova — Full-Stack E-Commerce Application

A production-ready, full-stack e-commerce platform built with **React + FastAPI + MySQL**.

## ✨ Features

### Customer
- 🛍️ Browse, search, and filter products by category/price
- 🛒 Persistent shopping cart with real-time stock validation
- 💳 Checkout with shipping address form
- 📦 Order tracking with timeline visualization
- 👤 Profile management with password change

### Admin
- 📊 Analytics dashboard (revenue, orders, top products)
- 📦 Full product CRUD with image URL, stock, category
- 🏷️ Category management
- 🚚 Order management with inline status updates
- 👥 User management with role promotion/demotion

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18, Vite, Tailwind CSS, React Router v6, Axios, Recharts |
| Backend | Python FastAPI, SQLAlchemy ORM, Pydantic v2 |
| Auth | JWT (python-jose), bcrypt (passlib) |
| Database | MySQL 8.0 |
| Deploy | Vercel (FE) + Railway/Render (BE) |

## 🚀 Quick Start

### 1. Backend
```bash
cd backend
copy .env.example .env   # Update DATABASE_URL with your MySQL credentials
py -m pip install -r requirements.txt pydantic-settings
py -m uvicorn app.main:app --reload --port 8000
py app/utils/seed_data.py   # Seed sample data
```

### 2. Frontend
```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173**

### Default Credentials (after seeding)
| Role | Email | Password |
|------|-------|----------|
| Admin | admin@ecommerce.com | admin123 |
| Customer | user@ecommerce.com | user123 |

## 📁 Project Structure

```
ecommerce/
├── backend/        # Python FastAPI
├── frontend/       # React + Vite + Tailwind
└── docs/           # ER Diagram, API Docs, Setup Guide
```

## 📖 Documentation

- [ER Diagram](docs/ER_Diagram.md)
- [API Documentation](docs/API_Documentation.md)
- [Setup Guide](docs/Setup_Guide.md)

## 🔐 Security

- JWT access tokens with configurable expiry
- bcrypt password hashing
- Role-based route guards on both frontend and backend
- SQL injection protection via SQLAlchemy ORM
- CORS configured for specific origins only

## 📡 API

Interactive API docs available at: `http://localhost:8000/docs`

## 🚢 Deployment

See [Setup Guide](docs/Setup_Guide.md) for Vercel + Railway/Render deployment instructions.

---

Built with ❤️ using FastAPI + React
