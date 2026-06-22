# ER Diagram — ShopNova E-Commerce Database

## Entity Relationship Diagram

```mermaid
erDiagram
    USERS {
        int id PK
        varchar name
        varchar email
        varchar password
        enum role
        datetime created_at
    }

    CATEGORIES {
        int id PK
        varchar name
        text description
    }

    PRODUCTS {
        int id PK
        int category_id FK
        varchar name
        text description
        float price
        int stock
        varchar image_url
        boolean is_active
        datetime created_at
    }

    CART {
        int id PK
        int user_id FK
        int product_id FK
        int quantity
    }

    ORDERS {
        int id PK
        int user_id FK
        float total_amount
        enum status
        varchar order_number
        varchar shipping_address
        datetime order_date
    }

    ORDER_ITEMS {
        int id PK
        int order_id FK
        int product_id FK
        int quantity
        float price
    }

    USERS ||--o{ CART : "has"
    USERS ||--o{ ORDERS : "places"
    CATEGORIES ||--o{ PRODUCTS : "contains"
    PRODUCTS ||--o{ CART : "added to"
    PRODUCTS ||--o{ ORDER_ITEMS : "included in"
    ORDERS ||--o{ ORDER_ITEMS : "contains"
```

## Table Descriptions

| Table | Purpose |
|-------|---------|
| `users` | Stores customer and admin accounts with bcrypt-hashed passwords |
| `categories` | Product categories for filtering and organization |
| `products` | Product catalog with pricing, stock, and image URL |
| `cart` | Persistent per-user shopping cart (many-to-many: users ↔ products) |
| `orders` | Customer orders with shipping details and status tracking |
| `order_items` | Line items within each order (price snapshot at time of order) |

## Key Design Decisions

- **Soft delete on products** — `is_active = False` instead of hard delete to preserve order history
- **Price snapshot in order_items** — stores price at time of order, not current price (prevents retroactive changes)
- **UUID order numbers** — `ORD-XXXXXXXX` format for human-readable order tracking
- **Role-based access** — `users.role` enum: `user` | `admin`
