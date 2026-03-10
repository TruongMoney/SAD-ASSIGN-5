# BookStore Microservices Architecture

## Project Overview
This is a complete microservices implementation of a BookStore system using Django REST Framework. The system decomposes a monolithic application into 12 independent microservices that communicate via REST APIs.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        API Gateway (Port 8000)                           │
│         Central entry point routing requests to microservices            │
└─────────┬──────────────────────────────────────────────────────────────┘
          │
    ┌─────┴──────────────────────────────────────────────────────┐
    │                                                             │
    ▼                                                             ▼
┌───────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│ Book Service      │  │ Cart Service     │  │ Customer Service │
│ (Port 8001)       │  │ (Port 8002)      │  │ (Port 8003)      │
│ - CRUD Books      │  │ - Manage Carts   │  │ - User Accounts  │
│ - Search Books    │  │ - Add/Remove     │  │ - Auto Cart      │
└─────────┬─────────┘  │   Items          │  │ - Profile Mgmt   │
          │            └──────────────────┘  └──────────────────┘
          │
    ┌─────┴──────────────────────────────────────────────────────┐
    │                                                             │
    ▼                                                             ▼
┌───────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│ Order Service     │  │ Payment Service  │  │ Shipping Service │
│ (Port 8004)       │  │ (Port 8007)      │  │ (Port 8006)      │
│ - Create Orders   │  │ - Process Pay    │  │ - Track Orders   │
│ - OrderItems      │  │ - Payment Status │  │ - Shipping Info  │
│ - Checkout        │  │ - Transactions   │  │ - Delivery Est   │
└───────────────────┘  └──────────────────┘  └──────────────────┘

┌───────────────────────────────────────────────────────────────────────┐
│                     Supporting Services                               │
├─────────────────┬──────────────────┬──────────────────┬──────────────┤
│ Catalog Service │ Comment/Rate     │ Recommender AI   │ Staff Service│
│ (Port 8005)     │ Service (8010)   │ Service (8011)   │ (Port 8008)  │
├─────────────────┼──────────────────┼──────────────────┼──────────────┤
│ Manager Service │
│ (Port 8009)     │
└─────────────────┴──────────────────────────────────────────────────────┘
```

## Services Description

### 1. **API Gateway** (Port 8000)
- Central routing point for all client requests
- Health check endpoint
- Request routing to appropriate services
- Service discovery and failover

### 2. **Book Service** (Port 8001)
- Manages book inventory
- CRUD operations for books
- Book details and metadata
- Stock management

### 3. **Cart Service** (Port 8002)
- Shopping cart management
- Add/remove items from cart
- View cart contents
- Calculate totals
- Integrates with Book Service for validation

### 4. **Customer Service** (Port 8003)
- User registration and management
- Customer profiles
- Automatic cart creation on registration
- Customer information storage
- Integrates with Cart Service

### 5. **Order Service** (Port 8004)
- Order creation and management
- Order tracking
- Order items management
- Checkout process
- Triggers Payment and Shipping services

### 6. **Payment Service** (Port 8007)
- Payment processing
- Multiple payment methods (Credit Card, Bank Transfer, PayPal, COD)
- Payment status tracking
- Transaction management
- Integrates with Order Service

### 7. **Shipping Service** (Port 8006)
- Shipment management
- Tracking number generation
- Shipping method selection
- Delivery estimation
- Status updates
- Integrates with Order Service

### 8. **Catalog Service** (Port 8005)
- Book categories management
- Category-based organization
- Catalog browsing support

### 9. **Comment/Rate Service** (Port 8010)
- Book reviews and ratings
- Customer feedback
- Rating aggregation
- Review management
- CRUD operations on reviews

### 10. **Recommender AI Service** (Port 8011)
- Personalized recommendations
- Recommendation algorithm
- Score-based suggestions
- Customer preference learning
- Top recommendations across store

### 11. **Staff Service** (Port 8008)
- Staff member management
- Position tracking
- Staff information storage
- Access control

### 12. **Manager Service** (Port 8009)
- Business metrics tracking
- Revenue monitoring
- Order statistics
- Customer analytics
- Manager profiles and access

## Technology Stack

- **Framework**: Django 5.2.10
- **API**: Django REST Framework 3.14.0
- **Inter-service Communication**: HTTP/REST with `requests` library
- **Containerization**: Docker & Docker Compose
- **Database**: SQLite (per service - independent databases)
- **Python**: 3.11

## Database Design

Each service has its own independent database (SQLite):
- No direct database sharing between services
- All communication through REST APIs
- Maintains microservices isolation principle
- Easier scaling and maintenance

## Key Features Implemented

### 1. Customer Registration Flow
```
POST /api/customers/ → Creates Customer + Auto-creates Cart in Cart Service
```

### 2. Shopping Cart Management
```
GET /api/carts/<customer_id>/ → View cart
POST /api/carts/add-item/ → Add book to cart
PUT /api/carts/<customer_id>/<book_id>/ → Update quantity
DELETE /api/carts/<customer_id>/<book_id>/remove/ → Remove item
```

### 3. Order and Checkout
```
POST /api/orders/ → Create order from cart items
POST /api/orders/<order_id>/checkout/ → Checkout with payment & shipping selection
```

### 4. Book Reviews and Ratings
```
POST /api/reviews/ → Add review
GET /api/books/<book_id>/rating/ → Get average rating
PUT /api/reviews/<review_id>/ → Update review
```

### 5. Recommendations
```
POST /api/recommendations/generate/ → Generate personalized recommendations
GET /api/recommendations/customer/<customer_id>/ → Get customer recommendations
GET /api/recommendations/top/ → Get top recommendations
```

## Inter-Service Communication

Services communicate via HTTP REST APIs:

```
Customer Service → Cart Service (create cart)
                → Order Service (view orders)
                
Cart Service → Book Service (validate books exist)

Order Service → Payment Service (process payment)
             → Shipping Service (create shipment)
             
API Gateway → All Services (routing)
```

## API Endpoints Summary

### API Gateway
- `GET /api/health/` - Health check of all services

### Books
- `GET /api/books/` - List all books
- `POST /api/books/` - Create book
- `GET /api/books/<id>/` - Get book details
- `PUT /api/books/<id>/` - Update book
- `DELETE /api/books/<id>/` - Delete book

### Customers
- `GET /api/customers/` - List customers
- `POST /api/customers/` - Register new customer
- `GET /api/customers/<id>/` - Get customer

### Carts
- `GET /api/carts/<customer_id>/` - View cart
- `POST /api/carts/` - Create cart
- `POST /api/carts/add-item/` - Add item to cart
- `PUT /api/carts/<customer_id>/<book_id>/` - Update cart item
- `DELETE /api/carts/<customer_id>/<book_id>/remove/` - Remove item

### Orders
- `GET /api/orders/` - List orders
- `POST /api/orders/` - Create order
- `GET /api/orders/<id>/` - Get order details
- `POST /api/orders/<id>/checkout/` - Checkout order

### Reviews
- `GET /api/reviews/` - List reviews
- `POST /api/reviews/` - Create review
- `GET /api/books/<book_id>/rating/` - Get book rating
- `PUT /api/reviews/<id>/` - Update review
- `DELETE /api/reviews/<id>/` - Delete review

### Payments
- `GET /api/payments/` - List payments
- `POST /api/payments/` - Process payment
- `GET /api/payments/order/<order_id>/` - Get payment by order

### Shipments
- `GET /api/shipments/` - List shipments
- `POST /api/shipments/` - Create shipment
- `GET /api/shipments/order/<order_id>/` - Get shipment by order

### Recommendations
- `GET /api/recommendations/customer/<customer_id>/` - Customer recommendations
- `POST /api/recommendations/generate/` - Generate recommendations
- `GET /api/recommendations/top/` - Top recommendations

## Functional Requirements Met

✅ **Customer registration automatically creates a cart** - When a customer registers, the customer service calls the cart service to create an associated cart.

✅ **Staff manages books** - Staff service allows staff member management with different positions and access levels.

✅ **Customer adds books to cart, view cart, update cart** - Complete cart management with add, view, update, and remove operations.

✅ **Order triggers payment and shipping, customer select pay/ship methods** - Checkout process includes payment method selection and shipping method selection.

✅ **Customer can rate books** - Comment/Rate service provides full review and rating functionality with aggregated ratings.

## Deployment with Docker Compose

```bash
# Build and start all services
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f [service-name]

# Run migrations
docker-compose exec [service-name] python manage.py migrate
```

## Testing the System

### 1. Create a Customer
```bash
curl -X POST http://localhost:8000/api/customers/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com"
  }'
```

### 2. Create a Book
```bash
curl -X POST http://localhost:8000/api/books/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Django for Beginners",
    "author": "William Vincent",
    "price": "29.99",
    "stock": 100
  }'
```

### 3. Add Book to Cart
```bash
curl -X POST http://localhost:8000/api/carts/add-item/ \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "book_id": 1,
    "quantity": 2
  }'
```

### 4. Create Order
```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "items": [
      {"book_id": 1, "quantity": 2, "price": 29.99}
    ]
  }'
```

### 5. Checkout
```bash
curl -X POST http://localhost:8000/api/orders/1/checkout/ \
  -H "Content-Type: application/json" \
  -d '{
    "payment_method": "credit_card",
    "shipping_method": "express"
  }'
```

## File Structure

```
bookstore-micro05/
├── api-gateway/                    # Central API Gateway
├── book-service/                   # Book Management Service
├── cart-service/                   # Shopping Cart Service
├── catalog-service/                # Book Catalog Service
├── comment-rate-service/           # Reviews & Ratings Service
├── customer-service/               # Customer Management Service
├── manager-service/                # Business Metrics Service
├── order-service/                  # Order Management Service
├── pay-service/                    # Payment Service
├── recommender-ai-service/         # Recommendation Engine
├── ship-service/                   # Shipping Service
├── staff-service/                  # Staff Management Service
├── docker-compose.yml              # Docker Compose Configuration
└── README.md                        # This file
```

## Notes

- Each service runs on a different port (8000-8011)
- Services communicate through a Docker network
- All services use SQLite for simplicity, but can be upgraded to PostgreSQL
- Error handling implemented with HTTP status codes
- Automatic cart creation on customer registration
- Transactional workflows for orders, payments, and shipments

## Future Enhancements

- Add authentication/authorization (JWT tokens)
- Implement message queues (RabbitMQ, Kafka) for async operations
- Add distributed logging and monitoring
- Implement circuit breakers and retries
- Database upgrade to PostgreSQL
- Caching with Redis
- API versioning
- Rate limiting and throttling
- Comprehensive test suite
- CI/CD pipeline
