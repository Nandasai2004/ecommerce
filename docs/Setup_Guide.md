# Setup Guide — ShopNova E-Commerce Application

## Prerequisites

| Tool | Required Version |
|------|-----------------|
| Python | 3.10+ (use `py` on Windows) |
| Node.js | 18+ |
| MySQL | 8.0+ |
| Git | Any |

---

## 1. Clone / Open the Project

```bash
# The project is at:
c:\Users\gorla\OneDrive\Desktop\ecommerce\
```

---

## 2. MySQL Database Setup

```sql
-- Open MySQL Workbench or CLI and run:
CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ecom_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON ecommerce_db.* TO 'ecom_user'@'localhost';
FLUSH PRIVILEGES;
```

---

## 3. Backend Setup

```bash
# From project root
cd backend

# Copy env file and configure
copy .env.example .env
# Edit .env with your MySQL credentials

# Install dependencies
py -m pip install -r requirements.txt pydantic-settings

# Start the server (tables are auto-created on startup)
py -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Seed Sample Data

```bash
# In a new terminal (backend directory)
py app/utils/seed_data.py
```

This creates:
- 🛡️ Admin: `admin@ecommerce.com` / `admin123`
- 👤 User: `user@ecommerce.com` / `user123`
- 5 categories + 10 sample products

### Verify Backend

Open http://localhost:8000/docs — you should see the Swagger UI.

---

## 4. Frontend Setup

```bash
# From project root
cd frontend

# Copy env file
copy .env.example .env
# VITE_API_URL=http://localhost:8000 (default, change if needed)

# Install dependencies (already done)
npm install

# Start dev server
npm run dev
```

Open http://localhost:5173

---

## 5. Production Build

```bash
# Frontend
cd frontend && npm run build

# Backend - use gunicorn in production
py -m pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

---

## 6. Deployment

### Frontend → Vercel

1. Push `frontend/` to a GitHub repository
2. Import on [vercel.com](https://vercel.com)
3. Set environment variable: `VITE_API_URL=https://your-backend.railway.app`
4. Deploy

### Backend → Railway / Render

**Railway:**
1. Create a new Railway project
2. Add a MySQL service (get the DATABASE_URL)
3. Deploy the `backend/` folder
4. Set all environment variables from `.env`
5. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

**Render:**
1. Create Web Service from GitHub
2. Root directory: `backend`
3. Build command: `pip install -r requirements.txt pydantic-settings`
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

---

## 7. Environment Variables Reference

### Backend (`.env`)
| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | MySQL connection string | `mysql+pymysql://user:pass@host/db` |
| `SECRET_KEY` | JWT signing secret (min 32 chars) | `super-secret-key-32-chars-minimum` |
| `ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime | `1440` (24 hours) |
| `FRONTEND_URL` | CORS allowed origin | `http://localhost:5173` |

### Frontend (`.env`)
| Variable | Description | Example |
|----------|-------------|---------|
| `VITE_API_URL` | Backend API base URL | `http://localhost:8000` |

---

## 8. Project Structure

```
ecommerce/
├── backend/          # FastAPI Python backend
│   ├── app/
│   │   ├── main.py         # App entry point
│   │   ├── database.py     # SQLAlchemy setup
│   │   ├── models/         # ORM models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── routers/        # API route handlers
│   │   ├── core/           # Security & config
│   │   └── utils/          # Seed data script
│   ├── requirements.txt
│   └── .env
├── frontend/         # React + Vite + Tailwind
│   ├── src/
│   │   ├── api/            # Axios instance
│   │   ├── context/        # Auth & Cart contexts
│   │   ├── components/     # Reusable UI components
│   │   └── pages/
│   │       ├── auth/       # Login, Register
│   │       ├── user/       # Home, Products, Cart, etc.
│   │       └── admin/      # Dashboard, CRUD pages
│   └── .env
└── docs/             # Documentation
    ├── ER_Diagram.md
    ├── API_Documentation.md
    └── Setup_Guide.md
```
