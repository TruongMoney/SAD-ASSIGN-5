# BookStore Microservices System

## Quick Overview
This is a complete microservices implementation of an e-commerce bookstore using Django REST Framework. The system consists of 12 independent services that communicate via REST APIs.

## 🎯 Features Implemented

### ✅ Functional Requirements
- [x] Customer registration automatically creates a cart
- [x] Staff manages books  
- [x] Customer adds books to cart, view cart, update cart
- [x] Order triggers payment and shipping with method selection
- [x] Customer can rate and review books

### ✅ Technical Requirements  
- [x] Django REST Framework for all APIs
- [x] REST inter-service communication
- [x] Docker Compose orchestration
- [x] Independent databases (SQLite per service)
- [x] 12 independent microservices
- [x] API Gateway for routing
- [x] Complete documentation

## 📦 Services (12 Total)

1. **API Gateway** - Central routing point
2. **Book Service** - Book management
3. **Cart Service** - Shopping cart management
4. **Customer Service** - User management
5. **Order Service** - Order processing
6. **Payment Service** - Payment handling
7. **Shipping Service** - Delivery tracking
8. **Catalog Service** - Book categories
9. **Comment/Rate Service** - Reviews & ratings
10. **Staff Service** - Staff management
11. **Manager Service** - Business metrics
12. **Recommender AI Service** - Recommendations

## 🚀 Quick Start

### Using Docker (Recommended)
```bash
cd /Users/truong/year4semester2/SAD/ASSIGNMENT_5/bookstore-micro05
docker-compose up -d
```

### Access Points
- **API Gateway**: http://localhost:8000/api/
- **Services**: http://localhost:8001-8011/api/

## 📖 Documentation

- **ARCHITECTURE.md** - System design and service architecture
- **API_DOCUMENTATION.md** - Complete API reference
- **README.md** - Setup and running guide

## 🔄 Example Workflow

```bash
# 1. Register customer
curl -X POST http://localhost:8000/api/customers/ \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "email": "john@example.com"}'

# 2. Create book
curl -X POST http://localhost:8000/api/books/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Django Book", "author": "Author", "price": "29.99", "stock": 100}'

# 3. Add to cart
curl -X POST http://localhost:8000/api/carts/add-item/ \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 1, "book_id": 1, "quantity": 1}'

# 4. Create order
curl -X POST http://localhost:8000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 1, "items": [{"book_id": 1, "quantity": 1, "price": 29.99}]}'

# 5. Checkout
curl -X POST http://localhost:8000/api/orders/1/checkout/ \
  -H "Content-Type: application/json" \
  -d '{"payment_method": "credit_card", "shipping_method": "express"}'

# 6. Review book
curl -X POST http://localhost:8000/api/reviews/ \
  -H "Content-Type: application/json" \
  -d '{"book_id": 1, "customer_id": 1, "rating": 5, "comment": "Great!"}'
```

## 🛠️ Technology Stack

- **Framework**: Django 5.2.10
- **API**: Django REST Framework 3.14.0
- **Communication**: HTTP/REST
- **Containerization**: Docker & Docker Compose
- **Database**: SQLite (independent per service)
- **Python**: 3.11

## 📊 Architecture

All 12 services run independently with complete separation:
- Each service has its own database
- Services communicate via REST APIs
- API Gateway provides single entry point
- Automatic service discovery in Docker

## ✨ Key Highlights

✅ **Microservices Pattern** - True service independence
✅ **RESTful Design** - Standard HTTP protocols
✅ **Scalability** - Each service can scale independently  
✅ **Maintainability** - Clear separation of concerns
✅ **Documentation** - Comprehensive API docs
✅ **Containerization** - Easy deployment with Docker

## 📁 Project Structure

```
bookstore-micro05/
├── 12 service directories (book, cart, customer, etc.)
├── docker-compose.yml
├── ARCHITECTURE.md
├── API_DOCUMENTATION.md
└── README.md
```

## 🎓 Learning Outcomes

This project demonstrates:
- Microservices architecture patterns
- Django REST Framework usage
- Service-to-service communication
- Docker containerization
- API design principles
- Independent database management
- Complete e-commerce workflow

## 📝 Notes

- All services use SQLite for simplicity (can be upgraded to PostgreSQL)
- Complete inter-service communication implemented
- Error handling with proper HTTP status codes
- Automatic cart creation on customer registration
- Transactional workflows for complex operations

---

**Project Status**: ✅ Complete with all 12 services, Docker setup, and documentation
