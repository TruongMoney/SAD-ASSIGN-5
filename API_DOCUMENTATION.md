# BookStore Microservices - Complete API Documentation

## Base URL
- **Gateway**: `http://localhost:8000/api/`
- **Direct Services**: 
  - Books: `http://localhost:8001/api/`
  - Cart: `http://localhost:8002/api/`
  - Customer: `http://localhost:8003/api/`
  - And so on...

---

## 1. BOOK SERVICE API

### Get All Books
**Request:**
```http
GET /books/
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Django for Beginners",
    "author": "William Vincent",
    "price": "29.99",
    "stock": 100
  }
]
```

### Create Book
**Request:**
```http
POST /books/
Content-Type: application/json

{
  "title": "Advanced Python",
  "author": "Mark Lutz",
  "price": "59.99",
  "stock": 50
}
```

**Response:**
```json
{
  "id": 2,
  "title": "Advanced Python",
  "author": "Mark Lutz",
  "price": "59.99",
  "stock": 50
}
```

### Get Book by ID
**Request:**
```http
GET /books/1/
```

### Update Book
**Request:**
```http
PUT /books/1/
Content-Type: application/json

{
  "title": "Django for Beginners (2nd Edition)",
  "stock": 95
}
```

### Delete Book
**Request:**
```http
DELETE /books/1/
```

---

## 2. CUSTOMER SERVICE API

### Register Customer
**Request:**
```http
POST /customers/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com"
}
```

**Response:**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com"
}
```
*Note: This automatically creates a cart in the Cart Service*

### Get All Customers
**Request:**
```http
GET /customers/
```

### Get Customer by ID
**Request:**
```http
GET /customers/1/
```

---

## 3. CART SERVICE API

### View Cart
**Request:**
```http
GET /carts/1/
```

**Response:**
```json
{
  "cart_id": 1,
  "customer_id": 1,
  "items": [
    {
      "id": 1,
      "book_id": 1,
      "quantity": 2
    }
  ]
}
```

### Add Item to Cart
**Request:**
```http
POST /carts/add-item/
Content-Type: application/json

{
  "customer_id": 1,
  "book_id": 1,
  "quantity": 2
}
```

**Response:**
```json
{
  "id": 1,
  "book_id": 1,
  "quantity": 2
}
```

### Update Cart Item
**Request:**
```http
PUT /carts/1/1/
Content-Type: application/json

{
  "quantity": 3
}
```

### Remove from Cart
**Request:**
```http
DELETE /carts/1/1/remove/
```

---

## 4. ORDER SERVICE API

### Create Order
**Request:**
```http
POST /orders/
Content-Type: application/json

{
  "customer_id": 1,
  "items": [
    {
      "book_id": 1,
      "quantity": 2,
      "price": 29.99
    }
  ]
}
```

**Response:**
```json
{
  "id": 1,
  "customer_id": 1,
  "status": "pending",
  "total_price": "59.98",
  "items": [...],
  "created_at": "2024-03-09T10:30:00Z"
}
```

### Get Orders (by customer)
**Request:**
```http
GET /orders/?customer_id=1
```

### Get Order by ID
**Request:**
```http
GET /orders/1/
```

### Checkout Order
**Request:**
```http
POST /orders/1/checkout/
Content-Type: application/json

{
  "payment_method": "credit_card",
  "shipping_method": "express"
}
```

**Response:**
```json
{
  "id": 1,
  "customer_id": 1,
  "status": "paid",
  "payment_method": "credit_card",
  "shipping_method": "express",
  "total_price": "59.98"
}
```

---

## 5. PAYMENT SERVICE API

### Process Payment
**Request:**
```http
POST /payments/
Content-Type: application/json

{
  "order_id": 1,
  "amount": 59.98,
  "method": "credit_card"
}
```

**Response:**
```json
{
  "id": 1,
  "order_id": 1,
  "amount": "59.98",
  "method": "credit_card",
  "status": "completed",
  "transaction_id": "TXN-ABC123XYZ",
  "created_at": "2024-03-09T10:35:00Z"
}
```

### Get Payments
**Request:**
```http
GET /payments/
```

### Get Payment by Order
**Request:**
```http
GET /payments/order/1/
```

---

## 6. SHIPPING SERVICE API

### Create Shipment
**Request:**
```http
POST /shipments/
Content-Type: application/json

{
  "order_id": 1,
  "customer_id": 1,
  "method": "express"
}
```

**Response:**
```json
{
  "id": 1,
  "order_id": 1,
  "customer_id": 1,
  "status": "pending",
  "method": "express",
  "tracking_number": "TRACK-ABC123DEF456",
  "estimated_delivery": "2024-03-12",
  "shipped_date": "2024-03-09T10:40:00Z"
}
```

### Get Shipments
**Request:**
```http
GET /shipments/
```

### Get Shipment by Order
**Request:**
```http
GET /shipments/order/1/
```

### Update Shipment Status
**Request:**
```http
PUT /shipments/1/
Content-Type: application/json

{
  "status": "on_transit"
}
```

---

## 7. COMMENT/RATE SERVICE API

### Add Review
**Request:**
```http
POST /reviews/
Content-Type: application/json

{
  "book_id": 1,
  "customer_id": 1,
  "rating": 5,
  "comment": "Excellent book! Very informative."
}
```

**Response:**
```json
{
  "id": 1,
  "book_id": 1,
  "customer_id": 1,
  "rating": 5,
  "comment": "Excellent book! Very informative.",
  "created_at": "2024-03-09T10:45:00Z"
}
```

### Get Book Rating
**Request:**
```http
GET /books/1/rating/
```

**Response:**
```json
{
  "book_id": 1,
  "average_rating": 4.5,
  "total_reviews": 10,
  "reviews": [...]
}
```

### Get Reviews
**Request:**
```http
GET /reviews/?book_id=1
GET /reviews/?customer_id=1
```

### Update Review
**Request:**
```http
PUT /reviews/1/
Content-Type: application/json

{
  "rating": 4,
  "comment": "Updated review"
}
```

### Delete Review
**Request:**
```http
DELETE /reviews/1/
```

---

## 8. RECOMMENDER SERVICE API

### Generate Recommendations
**Request:**
```http
POST /recommendations/generate/
Content-Type: application/json

{
  "customer_id": 1
}
```

**Response:**
```json
[
  {
    "id": 1,
    "customer_id": 1,
    "recommended_book_id": 5,
    "score": 0.92,
    "created_at": "2024-03-09T10:50:00Z"
  }
]
```

### Get Customer Recommendations
**Request:**
```http
GET /recommendations/customer/1/
```

### Get Top Recommendations
**Request:**
```http
GET /recommendations/top/?limit=5
```

---

## 9. CATEGORY/CATALOG SERVICE API

### Get Categories
**Request:**
```http
GET /categories/
```

### Create Category
**Request:**
```http
POST /categories/
Content-Type: application/json

{
  "name": "Python",
  "description": "Python programming books"
}
```

### Get Category by ID
**Request:**
```http
GET /categories/1/
```

### Update Category
**Request:**
```http
PUT /categories/1/
Content-Type: application/json

{
  "name": "Python Programming",
  "description": "Updated description"
}
```

---

## 10. STAFF SERVICE API

### Get Staff Members
**Request:**
```http
GET /staffs/
```

### Create Staff
**Request:**
```http
POST /staffs/
Content-Type: application/json

{
  "name": "Jane Smith",
  "email": "jane@bookstore.com",
  "position": "Manager",
  "phone": "123-456-7890"
}
```

### Get Staff by ID
**Request:**
```http
GET /staffs/1/
```

### Update Staff
**Request:**
```http
PUT /staffs/1/
Content-Type: application/json

{
  "position": "Senior Manager"
}
```

### Delete Staff
**Request:**
```http
DELETE /staffs/1/
```

---

## 11. MANAGER SERVICE API

### Get Managers
**Request:**
```http
GET /managers/
```

### Create Manager
**Request:**
```http
POST /managers/
Content-Type: application/json

{
  "name": "Alice Johnson",
  "email": "alice@bookstore.com",
  "department": "Sales",
  "access_level": 2
}
```

### Get Business Metrics
**Request:**
```http
GET /metrics/
```

**Response:**
```json
[
  {
    "id": 1,
    "date": "2024-03-09",
    "total_orders": 50,
    "total_revenue": "2500.00",
    "total_customers": 120
  }
]
```

---

## 12. API GATEWAY

### Health Check
**Request:**
```http
GET /health/
```

**Response:**
```json
{
  "gateway": "online",
  "services": {
    "book": "online",
    "cart": "online",
    "customer": "online",
    "order": "online",
    "catalog": "online",
    "ship": "online",
    "pay": "online",
    "staff": "online",
    "manager": "online",
    "comment_rate": "online",
    "recommender": "online"
  }
}
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 204 | No Content - Successful deletion |
| 400 | Bad Request - Invalid parameters |
| 404 | Not Found - Resource not found |
| 500 | Server Error - Internal error |

## Error Response Format

```json
{
  "error": "Description of what went wrong"
}
```

## Common Workflows

### Complete Shopping Journey

1. **Register Customer**
   ```
   POST /customers/
   ```

2. **View Books**
   ```
   GET /books/
   ```

3. **Add to Cart**
   ```
   POST /carts/add-item/
   ```

4. **View Cart**
   ```
   GET /carts/{customer_id}/
   ```

5. **Create Order**
   ```
   POST /orders/
   ```

6. **Checkout**
   ```
   POST /orders/{order_id}/checkout/
   ```

7. **Review Purchase**
   ```
   POST /reviews/
   GET /books/{book_id}/rating/
   ```

---

## Rate Limiting

Currently not implemented, but can be added with:
- Django REST Framework throttling
- IP-based or user-based limits

## Authentication

Currently uses no authentication. Recommended additions:
- JWT tokens
- API keys
- OAuth 2.0
