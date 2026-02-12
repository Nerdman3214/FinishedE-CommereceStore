# E-Commerce Store

Full-stack e-commerce application with FastAPI backend and Next.js frontend.

## 🏗️ Architecture

```
├── app/                          # Backend (FastAPI + PostgreSQL)
│   ├── main.py                   # Application entry point
│   ├── db/
│   │   ├── models.py             # SQLAlchemy models
│   │   ├── session.py            # Database configuration
│   │   └── migrations/
│   ├── auth/                     # Authentication module
│   │   ├── routes.py
│   │   ├── schemas.py
│   │   └── service.py
│   ├── products/                 # Products module
│   │   ├── routes.py
│   │   ├── schemas.py
│   │   └── service.py
│   ├── cart/                     # Cart module (to be implemented)
│   ├── orders/                   # Orders module (to be implemented)
│   └── admin/                    # Admin module (to be implemented)
├── frontend/                     # Frontend (Next.js + TypeScript)
│   ├── app/
│   │   ├── page.tsx              # Home page
│   │   ├── admin/page.tsx        # Admin portal
│   │   └── auth/login/page.tsx   # Customer login
│   └── ...
├── init_db.py                    # Database initialization script
└── reset_db.py                   # Database reset script
```

## 🗄️ Database

**PostgreSQL** database with the following tables:

### Users Table
- `id` (Primary Key)
- `email` (Unique)
- `username` (Unique)
- `hashed_password`
- `is_active` (1 = active, 0 = inactive)
- `is_admin` (1 = admin, 0 = regular user)
- **`is_owner`** (1 = owner, 0 = non-owner) ✨ **NEW**
- `created_at`

### Products Table
- Product details (id, name, description, price, stock, category, image_url)

### Cart Items Table
- Shopping cart functionality

### Orders Table
- Order management with order items

## 🔐 Owner Account

The database includes an **owner** designation for administrative access:

### Default Owner Credentials:
```
Email: owner@ecommerce.com
Password: owner123
```

⚠️ **Important**: Change this password after first login!

### User Roles:
- **Owner** (`is_owner=1`): Full system access, super admin
- **Admin** (`is_admin=1`): Administrative access
- **Customer** (`is_admin=0, is_owner=0`): Regular user

## 🚀 Getting Started

### Prerequisites
- Python 3.12+
- Node.js 18+
- PostgreSQL database

### Database Setup

1. **Configure Database URL** (already set in `app/db/session.py`):
```python
DATABASE_URL = "postgresql://postgres:1234@localhost:5432/postgres"
```

2. **Initialize Database** (creates tables and owner account):
```bash
cd /home/steven/FinishedE-CommereceStore
/home/steven/FinishedE-CommereceStore/.venv/bin/python init_db.py
```

3. **Reset Database** (if needed - deletes all data):
```bash
/home/steven/FinishedE-CommereceStore/.venv/bin/python reset_db.py
```

### Backend Setup

1. **Install dependencies** (already installed in virtual environment):
```bash
cd /home/steven/FinishedE-CommereceStore
source .venv/bin/activate  # or use full path
pip install -r requirements.txt
```

2. **Run the backend**:
```bash
/home/steven/FinishedE-CommereceStore/.venv/bin/uvicorn app.main:app --reload --port 8002
```

**Backend URL**: http://127.0.0.1:8002  
**API Docs**: http://127.0.0.1:8002/docs

### Frontend Setup

1. **Install dependencies**:
```bash
cd frontend
npm install
```

2. **Run the frontend**:
```bash
npm run dev
```

**Frontend URL**: http://localhost:3000

## 🌐 Application URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://127.0.0.1:8002 |
| API Documentation | http://127.0.0.1:8002/docs |
| ReDoc | http://127.0.0.1:8002/redoc |

## 🔑 Authentication

### Password Hashing
- **Algorithm**: Argon2 (modern, secure password hashing)
- **JWT Tokens**: For session management
- **Token Expiry**: 30 minutes

### API Endpoints

#### Auth Endpoints
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token
- `GET /auth/me` - Get current user info

#### Product Endpoints
- `GET /products/` - List all products
- `GET /products/{id}` - Get product by ID
- `POST /products/` - Create product (Admin)
- `PUT /products/{id}` - Update product (Admin)
- `DELETE /products/{id}` - Delete product (Admin)

## 🎨 Frontend Features

### Home Page (`/`)
- Choose between **Admin Portal** or **Customer Portal**
- Modern gradient UI with Tailwind CSS

### Admin Portal (`/admin`)
- Displays backend API message
- Real-time connection status
- Shows API response with timestamp
- Beautiful blue gradient design
- Auto-fetches data on page load

### Customer Login (`/auth/login`)
- Login form for customers
- Green gradient design
- JWT token authentication

## 📦 Dependencies

### Backend
- **FastAPI**: Modern web framework
- **Uvicorn**: ASGI server
- **SQLAlchemy**: ORM for database
- **Psycopg2-binary**: PostgreSQL adapter
- **python-jose**: JWT tokens
- **passlib**: Password hashing
- **argon2-cffi**: Argon2 password hashing
- **email-validator**: Email validation

### Frontend
- **Next.js 14**: React framework
- **TypeScript**: Type safety
- **Tailwind CSS**: Styling
- **Axios**: HTTP client

## 🛠️ Development

### Database Migrations

Currently using simple table creation. For production, consider using Alembic:
```bash
pip install alembic
alembic init migrations
```

### Environment Variables

Create a `.env` file:
```env
DATABASE_URL=postgresql://postgres:1234@localhost:5432/postgres
SECRET_KEY=your-secret-key-here
```

## ✅ Testing the Application

1. **Start Backend**: Port 8002
2. **Start Frontend**: Port 3000
3. **Open Browser**: http://localhost:3000
4. **Click "Admin Portal"**
5. **See the message from backend API**: "Welcome to E-Commerce Store API"

This confirms the full-stack integration is working!

## 📝 Next Steps

- [ ] Implement cart functionality
- [ ] Implement orders module
- [ ] Add admin dashboard features
- [ ] Add product images
- [ ] Implement payment processing
- [ ] Add user profile management
- [ ] Implement email notifications
- [ ] Add product search and filtering

## 🔒 Security Notes

- Change the SECRET_KEY in production
- Change owner password after first login
- Use HTTPS in production
- Set up proper CORS policies
- Implement rate limiting
- Add input validation
- Use environment variables for sensitive data

## 📄 License

MIT License
