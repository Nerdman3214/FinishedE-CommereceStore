# ✅ Auth Dependencies Complete!

## 🎯 What's New

Created **`app/auth/dependencies.py`** with:

- ✅ `get_current_user()` - Extracts JWT token & fetches user
- ✅ `require_admin()` - Enforces admin-only access (RBAC)

## 🔐 New Routes Added

| Method | Endpoint | Dependency | Access |
|--------|----------|------------|--------|
| GET | `/auth/profile` | `get_current_user` | Any authenticated user |
| GET | `/auth/admin/test` | `require_admin` | Admin only |

## 📊 Test Users Created

| Email | Password | Role |
|-------|----------|------|
| owner@ecommerce.com | owner123 | owner |
| admin@ecommerce.com | admin123 | admin |

## 🧪 Test Checklist

### ✅ Step 1: Verify Server Running

Server is **LIVE** at: http://127.0.0.1:8003  
Swagger UI: http://127.0.0.1:8003/docs

### ✅ Step 2: Test Token Usage (Owner)

1. **Login as Owner**
   ```
   POST /auth/login
   {
     "email": "owner@ecommerce.com",
     "password": "owner123"
   }
   ```

2. **Copy the `access_token`**

3. **Authorize in Swagger**
   - Click 🔒 **Authorize** button (top right)
   - Paste: `Bearer <your_token>`
   - Click **Authorize**

4. **Test Protected Route**
   ```
   GET /auth/profile
   ```
   
   **Expected:** ✅ Returns owner user info
   
5. **Test Admin Route**
   ```
   GET /auth/admin/test
   ```
   
   **Expected:** ❌ 403 Forbidden - "Admin access required"
   
   **Why?** Owner role ≠ admin role

### ✅ Step 3: Test Admin Access

1. **Logout** (click Authorize → Logout)

2. **Login as Admin**
   ```
   POST /auth/login
   {
     "email": "admin@ecommerce.com",
     "password": "admin123"
   }
   ```

3. **Authorize with new token**

4. **Test Admin Route**
   ```
   GET /auth/admin/test
   ```
   
   **Expected:** ✅ Returns:
   ```json
   {
     "message": "Admin access granted!",
     "admin_email": "admin@ecommerce.com",
     "role": "admin"
   }
   ```

## 💡 How to Use in Your Routes

### Protected Route (Any User)

```python
from fastapi import APIRouter, Depends
from app.auth.dependencies import get_current_user
from app.auth.models import User

router = APIRouter()

@router.get("/profile")
def profile(user: User = Depends(get_current_user)):
    return {
        "email": user.email,
        "role": user.role
    }
```

### Admin-Only Route

```python
from app.auth.dependencies import require_admin

@router.post("/products")
def create_product(
    product: ProductCreate,
    admin: User = Depends(require_admin)
):
    # Only admins can reach this code
    return "Product created by admin!"
```

### Cart Example (User-Specific)

```python
@router.post("/cart/add")
def add_to_cart(
    product_id: int,
    quantity: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Each user has their own cart
    cart_item = CartItem(
        user_id=current_user.id,  # Automatically linked!
        product_id=product_id,
        quantity=quantity
    )
    db.add(cart_item)
    db.commit()
    return cart_item
```

## 🔍 Understanding RBAC

### Role Hierarchy

```
owner   → Full system access (not checked by require_admin)
admin   → Manage products, orders, users
customer → View products, manage own cart/orders
```

### Key Difference

- **`get_current_user`** - Accepts ANY authenticated user
- **`require_admin`** - Accepts ONLY users with `role = "admin"`

**Note:** `require_admin` does NOT accept owner! If you want both admin and owner, use:

```python
def require_admin_or_owner(current_user: User = Depends(get_current_user)):
    if current_user.role not in ["admin", "owner"]:
        raise HTTPException(status_code=403, detail="Admin/Owner access required")
    return current_user
```

## 🎯 What's Next?

Now that you have working auth dependencies, you can:

1. ✅ **Protect Cart Routes**
   ```python
   @router.get("/cart")
   def get_cart(user: User = Depends(get_current_user)):
       return user's cart
   ```

2. ✅ **Protect Order Routes**
   ```python
   @router.post("/orders")
   def create_order(user: User = Depends(get_current_user)):
       return create order for user
   ```

3. ✅ **Admin Product Management**
   ```python
   @router.post("/products")
   def create_product(admin: User = Depends(require_admin)):
       return create product
   ```

4. ✅ **User-Specific Data**
   ```python
   @router.get("/orders/my")
   def my_orders(user: User = Depends(get_current_user)):
       return orders WHERE user_id = user.id
   ```

## ✅ Dependencies Complete!

Your auth system now has:
- ✅ JWT token creation & validation
- ✅ Protected routes with `get_current_user`
- ✅ Role-based access control with `require_admin`
- ✅ Test users (owner & admin)
- ✅ Example routes in Swagger

**Test the checklist above, then move to Cart/Orders! 🚀**
