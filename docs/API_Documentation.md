# API Documentation — ShopNova E-Commerce API

Base URL: `http://localhost:8000`  
Interactive Docs: `http://localhost:8000/docs`

## Authentication

All protected endpoints require a Bearer token in the Authorization header:
```
Authorization: Bearer <access_token>
```

---

## Auth Endpoints

### POST `/api/auth/register`
Register a new user account.

**Request body:**
```json
{ "name": "John Doe", "email": "john@example.com", "password": "secret123" }
```
**Response:** `Token` with `access_token`, `token_type`, `user`

---

### POST `/api/auth/login`
Login and receive JWT token.

**Request body:**
```json
{ "email": "john@example.com", "password": "secret123" }
```
**Response:** `Token`

---

### GET `/api/auth/profile`
🔒 Requires: Any authenticated user

**Response:** `UserResponse`

---

### PUT `/api/auth/profile`
🔒 Requires: Any authenticated user

**Request body (all optional):**
```json
{ "name": "New Name", "email": "new@email.com", "password": "newpass" }
```

---

## Product Endpoints

### GET `/api/products`
List products with filters.

**Query params:**
| Param | Type | Default | Description |
|-------|------|---------|-------------|
| `page` | int | 1 | Page number |
| `page_size` | int | 12 | Items per page (max 100) |
| `search` | string | — | Search in name/description |
| `category_id` | int | — | Filter by category |
| `min_price` | float | — | Minimum price |
| `max_price` | float | — | Maximum price |
| `sort_by` | string | `newest` | `newest`, `price_asc`, `price_desc` |

**Response:** `ProductListResponse`

---

### GET `/api/products/{id}`
Get single product.

---

### POST `/api/products`
🔒 Requires: Admin

**Request body:**
```json
{
  "name": "Product Name",
  "description": "...",
  "price": 29.99,
  "stock": 100,
  "category_id": 1,
  "image_url": "https://...",
  "is_active": true
}
```

---

### PUT `/api/products/{id}`
🔒 Requires: Admin — Partial update supported.

---

### DELETE `/api/products/{id}`
🔒 Requires: Admin — Soft delete (sets `is_active = false`).

---

## Category Endpoints

### GET `/api/categories`
List all categories. Public.

### POST `/api/categories`
🔒 Admin. Body: `{ "name": "...", "description": "..." }`

### PUT `/api/categories/{id}`
🔒 Admin.

### DELETE `/api/categories/{id}`
🔒 Admin.

---

## Cart Endpoints

All cart endpoints require authentication.

### GET `/api/cart`
Returns `CartResponse` with items, total_items, total_amount.

### POST `/api/cart/add`
```json
{ "product_id": 5, "quantity": 2 }
```

### PUT `/api/cart/update`
```json
{ "cart_item_id": 3, "quantity": 5 }
```

### DELETE `/api/cart/remove`
```json
{ "cart_item_id": 3 }
```

---

## Order Endpoints

### POST `/api/orders`
🔒 Authenticated — Creates order from current cart, clears cart, decrements stock.
```json
{ "shipping_address": "123 Main St, NYC, NY 10001, US" }
```

### GET `/api/orders`
🔒 Returns current user's orders.

### GET `/api/orders/all`
🔒 Admin — Returns all orders.

### GET `/api/orders/{id}`
🔒 Returns specific order (admin can see all, users only own).

### PUT `/api/orders/status`
🔒 Admin only.
```json
{ "order_id": 5, "status": "shipped" }
```
Valid statuses: `pending`, `confirmed`, `processing`, `shipped`, `delivered`, `cancelled`

---

## Admin Endpoints

### GET `/api/admin/dashboard`
🔒 Admin — Returns dashboard analytics.

**Response:**
```json
{
  "total_users": 42,
  "total_products": 150,
  "total_orders": 320,
  "total_revenue": 45230.99,
  "pending_orders": 8,
  "recent_orders": [...],
  "top_products": [...]
}
```

### GET `/api/admin/users`
🔒 Admin — List all users.

### PUT `/api/admin/users/{user_id}/role?role=admin`
🔒 Admin — Promote/demote user role.

---

## Error Responses

All errors return:
```json
{ "detail": "Error message here" }
```

| Code | Meaning |
|------|---------|
| 400 | Bad Request / Validation Error |
| 401 | Unauthorized (missing/invalid token) |
| 403 | Forbidden (insufficient permissions) |
| 404 | Resource not found |
| 422 | Unprocessable Entity (schema mismatch) |
