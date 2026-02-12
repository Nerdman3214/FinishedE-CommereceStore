# 🎨 Frontend Pages Guide

## Navigation Map

```
http://localhost:3000
├── / (Home)
│   ├── Login button → /auth/login
│   ├── Register button → /auth/register
│   └── Get Started → /auth/login
│
├── /auth/login (Customer Login)
│   ├── Email + Password form
│   ├── Login → Redirects to /products
│   └── Register link → /auth/register
│
├── /auth/register (New Customer)
│   ├── Name + Email + Password form
│   ├── Register → Auto-login → /products
│   └── Login link → /auth/login
│
├── /products (Product Catalog) 🔒
│   ├── Product grid with:
│   │   - Name, description, price
│   │   - Stock quantity
│   │   - Add to Cart button
│   ├── Cart link → /cart
│   └── Orders link → /orders
│
├── /cart (Shopping Cart) 🔒
│   ├── Cart items with:
│   │   - Product name
│   │   - Quantity
│   │   - Price
│   ├── Total calculation
│   ├── Checkout button → Creates order
│   └── Continue Shopping → /products
│
├── /orders (Order History) 🔒
│   ├── List of orders with:
│   │   - Order ID
│   │   - Status
│   │   - Items
│   │   - Total price
│   └── Continue Shopping → /products
│
└── /admin (Admin Dashboard) 🔒👑
    ├── Create Product form:
    │   - Name, description
    │   - Price, stock
    │   - Image URL
    ├── Product table (all products)
    ├── Customer View link → /products
    └── Logout button

🔒 = Requires authentication (JWT token)
👑 = Requires admin role
```

---

## 📱 Page Descriptions

### 1. Home Page (`/`)
**Purpose**: Landing page and navigation hub

**Features**:
- Welcome message
- "Get Started" CTA
- Links to Login/Register
- Project description

**Tech**: Simple marketing page, no auth required

---

### 2. Login Page (`/auth/login`)
**Purpose**: Customer authentication

**Form Fields**:
- Email (required, type: email)
- Password (required, type: password)

**Flow**:
1. User enters credentials
2. Calls `api.login(email, password)`
3. Stores JWT token in localStorage
4. Redirects to `/products`

**Validation**:
- ❌ Invalid credentials → Error message
- ✅ Success → "Login successful! Redirecting..."

---

### 3. Register Page (`/auth/register`)
**Purpose**: New customer registration

**Form Fields**:
- Name (required, text)
- Email (required, email, unique)
- Password (required, min 6 chars)

**Flow**:
1. User fills form
2. Calls `api.register({name, email, password})`
3. Auto-login after registration
4. Stores JWT token
5. Redirects to `/products`

**Validation**:
- ❌ Email exists → Error message
- ❌ Password too short → Validation error
- ✅ Success → "Registration successful!"

---

### 4. Products Page (`/products`) 🔒
**Purpose**: Browse and shop products

**Protected**: Requires JWT token
- If not logged in → Redirect to `/auth/login`

**Layout**:
```
┌─────────────────────────────────────┐
│  Products                           │
│  [Cart] [Orders] [Logout]           │
├─────────────────────────────────────┤
│  ┌────────┐ ┌────────┐ ┌────────┐  │
│  │ Laptop │ │ Phone  │ │Headphon│  │
│  │ $999   │ │ $699   │ │ $199   │  │
│  │Stock:15│ │Stock:25│ │Stock:50│  │
│  │[+Cart] │ │[+Cart] │ │[+Cart] │  │
│  └────────┘ └────────┘ └────────┘  │
└─────────────────────────────────────┘
```

**Actions**:
- "Add to Cart" → Calls `api.addToCart(productId, 1)`
- Shows success message
- Cart updates in real-time

---

### 5. Cart Page (`/cart`) 🔒
**Purpose**: Review cart and checkout

**Protected**: Requires JWT token

**Layout**:
```
┌─────────────────────────────────────┐
│  Shopping Cart                      │
├─────────────────────────────────────┤
│  Laptop x1           $999.99        │
│  Wireless Mouse x2   $59.98         │
├─────────────────────────────────────┤
│  Total:              $1,059.97      │
│  [Checkout]  [Continue Shopping]    │
└─────────────────────────────────────┘
```

**Checkout Flow**:
1. User clicks "Checkout"
2. Calls `api.checkout()`
3. Backend:
   - Validates inventory
   - Creates order
   - Reduces stock
   - Clears cart
4. Success message
5. Redirect to `/orders`

**Edge Cases**:
- Empty cart → "Your cart is empty"
- Insufficient stock → Error message

---

### 6. Orders Page (`/orders`) 🔒
**Purpose**: View order history

**Protected**: Requires JWT token

**Layout**:
```
┌─────────────────────────────────────┐
│  My Orders                          │
├─────────────────────────────────────┤
│  Order #1               $1,059.97   │
│  Status: pending                    │
│  Items:                             │
│    - Laptop x1                      │
│    - Wireless Mouse x2              │
├─────────────────────────────────────┤
│  Order #2               $229.99     │
│  Status: pending                    │
│  Items:                             │
│    - Headphones x1                  │
└─────────────────────────────────────┘
```

**Features**:
- Displays all user orders
- Shows order details (ID, status, items, total)
- "Continue Shopping" link

---

### 7. Admin Page (`/admin`) 🔒👑
**Purpose**: Product management (admin only)

**Protected**: 
- Requires JWT token
- Requires admin role

**Layout**:
```
┌─────────────────────────────────────┐
│  Admin - Product Management         │
│  [Customer View] [Logout]           │
├─────────────────────────────────────┤
│  [Add New Product]                  │
├─────────────────────────────────────┤
│  Create New Product (form shown)    │
│  Name: [__________]                 │
│  Description: [________________]    │
│  Price: [____]  Stock: [____]       │
│  [Create Product]                   │
├─────────────────────────────────────┤
│  All Products Table                 │
│  ID | Name    | Price | Stock       │
│  1  | Laptop  | $999  | 15          │
│  2  | Phone   | $699  | 25          │
└─────────────────────────────────────┘
```

**Create Product Flow**:
1. Admin clicks "Add New Product"
2. Form appears
3. Fill in: name, description, price, stock, image URL
4. Calls `api.createProduct(data)`
5. Success → Product appears in table
6. Fail → "Admin access required"

---

## 🎨 Styling

### Color Scheme
- **Primary**: Green (auth pages)
- **Secondary**: Blue (product pages)
- **Accent**: Gray (backgrounds)
- **Success**: Green
- **Error**: Red

### Components
- **Forms**: Rounded corners, focus rings
- **Buttons**: Hover states, disabled states
- **Cards**: Shadow, padding
- **Grid**: Responsive 3-column layout

### Tailwind Classes Used
```css
- bg-gradient-to-br (gradient backgrounds)
- rounded-2xl (rounded cards)
- shadow-2xl (box shadows)
- hover:bg-blue-700 (hover states)
- focus:ring-2 (focus indicators)
- grid grid-cols-3 (product grid)
- disabled:opacity-50 (disabled buttons)
```

---

## 🔐 Authentication Flow

### How Pages Check Auth
```typescript
// In page component
const router = useRouter();

useEffect(() => {
  if (!isAuthenticated()) {
    router.push('/auth/login');
    return;
  }
  // Fetch data...
}, [router]);
```

### Token Management
```typescript
// Login
const response = await api.login(email, password);
setToken(response.access_token);

// Check auth
const token = localStorage.getItem('token');

// Logout
localStorage.removeItem('token');
router.push('/');
```

---

## 📡 API Integration

### API Client (`lib/api.ts`)
```typescript
// Base URL
export const API_URL = "http://127.0.0.1:8003";

// Auto JWT injection
const token = localStorage.getItem("token");
headers: { Authorization: `Bearer ${token}` }

// Methods
api.login(email, password)
api.register(data)
api.getProducts()
api.addToCart(productId, quantity)
api.getCart()
api.checkout()
api.getOrders()
api.createProduct(data)
```

---

## ✅ Testing Checklist

### User Registration
- [ ] Navigate to `/auth/register`
- [ ] Fill form with test data
- [ ] Submit → Should auto-login
- [ ] Check token in localStorage
- [ ] Should redirect to `/products`

### Browse Products
- [ ] Should see 5 products
- [ ] Each has price, stock
- [ ] "Add to Cart" buttons work
- [ ] Success message appears

### Shopping Cart
- [ ] Navigate to `/cart`
- [ ] Should see added items
- [ ] Total calculated correctly
- [ ] "Checkout" button visible

### Checkout
- [ ] Click "Checkout"
- [ ] Should create order
- [ ] Cart should clear
- [ ] Redirect to `/orders`
- [ ] Product stock reduced

### Admin Functions
- [ ] Login as admin
- [ ] Navigate to `/admin`
- [ ] Click "Add New Product"
- [ ] Fill form
- [ ] Submit → Product created
- [ ] Appears in table

---

## 🎯 Success Criteria

✅ All pages render without errors
✅ Authentication flow works
✅ Product browsing functional
✅ Cart add/view/checkout works
✅ Orders display correctly
✅ Admin can create products
✅ TypeScript compiles
✅ Tailwind styles apply
✅ Responsive on mobile

---

**Status**: ✅ All pages complete
**Frontend**: http://localhost:3000
**Backend**: http://127.0.0.1:8003

🎉 **Ready to demo!**
