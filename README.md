# BookStore Microservices - Setup and Running Guide

## Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Python 3.11+ (if running without Docker)
- Git

### Option 1: Using Docker Compose (Recommended)

1. **Clone the repository**
   ```bash
   cd /Users/truong/year4semester2/SAD/ASSIGNMENT_5/bookstore-micro05
   ```

2. **Start all services**
   ```bash
   docker-compose up -d
   ```

3. **Check service status**
   ```bash
   docker-compose ps
   ```

4. **Access services**
   - **Frontend (Web UI)**: http://localhost:3000/ ⭐ **START HERE**
   - API Gateway: http://localhost:8000/api/
   - Book Service: http://localhost:8001/api/
   - Cart Service: http://localhost:8002/api/
   - Customer Service: http://localhost:8003/api/
   - Order Service: http://localhost:8004/api/
   - Catalog Service: http://localhost:8005/api/
   - Ship Service: http://localhost:8006/api/
   - Pay Service: http://localhost:8007/api/
   - Staff Service: http://localhost:8008/api/
   - Manager Service: http://localhost:8009/api/
   - Comment/Rate Service: http://localhost:8010/api/
   - Recommender Service: http://localhost:8011/api/

5. **View logs**
   ```bash
   docker-compose logs -f [service-name]
   # Example:
   docker-compose logs -f api-gateway
   ```

6. **Stop all services**
   ```bash
   docker-compose down
   ```

### Option 2: Running Services Locally (Without Docker)

#### For Each Service:

1. **Create virtual environment**
   ```bash
   cd [service-directory]
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations**
   ```bash
   python manage.py migrate
   ```

4. **Start service** (run on different terminals)
   ```bash
   python manage.py runserver 0.0.0.0:8001  # for book-service
   ```

## Service Startup Order (for local development)

Run each command in a separate terminal window:

```bash
# Terminal 1 - Book Service
cd book-service
python manage.py runserver 0.0.0.0:8001

# Terminal 2 - Cart Service
cd cart-service
python manage.py runserver 0.0.0.0:8002

# Terminal 3 - Customer Service
cd customer-service
python manage.py runserver 0.0.0.0:8003

# Terminal 4 - Order Service
cd order-service
python manage.py runserver 0.0.0.0:8004

# Terminal 5 - Catalog Service
cd catalog-service
python manage.py runserver 0.0.0.0:8005

# Terminal 6 - Ship Service
cd ship-service
python manage.py runserver 0.0.0.0:8006

# Terminal 7 - Pay Service
cd pay-service
python manage.py runserver 0.0.0.0:8007

# Terminal 8 - Staff Service
cd staff-service
python manage.py runserver 0.0.0.0:8008

# Terminal 9 - Manager Service
cd manager-service
python manage.py runserver 0.0.0.0:8009

# Terminal 10 - Comment/Rate Service
cd comment-rate-service
python manage.py runserver 0.0.0.0:8010

# Terminal 11 - Recommender Service
cd recommender-ai-service
python manage.py runserver 0.0.0.0:8011

# Terminal 12 - API Gateway
cd api-gateway
python manage.py runserver 0.0.0.0:8000
```

## Testing the System

### Test 1: Create a Customer
```bash
curl -X POST http://localhost:8000/api/customers/ \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com"}'
```

### Test 2: Check Health
```bash
curl http://localhost:8000/api/health/
```

### Test 3: Create a Book
```bash
curl -X POST http://localhost:8001/api/books/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Django for Beginners",
    "author": "William Vincent",
    "price": "29.99",
    "stock": 100
  }'
```

### Test 4: Add Book to Cart
```bash
curl -X POST http://localhost:8002/api/carts/add-item/ \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 1, "book_id": 1, "quantity": 2}'
```

### Test 5: View Cart
```bash
curl http://localhost:8002/api/carts/1/
```

### Test 6: Create Order
```bash
curl -X POST http://localhost:8004/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "items": [{"book_id": 1, "quantity": 2, "price": 29.99}]
  }'
```

### Test 7: Checkout
```bash
curl -X POST http://localhost:8004/api/orders/1/checkout/ \
  -H "Content-Type: application/json" \
  -d '{"payment_method": "credit_card", "shipping_method": "express"}'
```

### Test 8: Add Review
```bash
curl -X POST http://localhost:8010/api/reviews/ \
  -H "Content-Type: application/json" \
  -d '{
    "book_id": 1,
    "customer_id": 1,
    "rating": 5,
    "comment": "Great book!"
  }'
```

### Test 9: Get Book Ratings
```bash
curl http://localhost:8010/api/books/1/rating/
```

### Test 10: Generate Recommendations
```bash
curl -X POST http://localhost:8011/api/recommendations/generate/ \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 1}'
```

## Troubleshooting

### Services won't start
- Check if ports are already in use: `netstat -ano | grep :8000`
- Make sure you're in the correct directory
- Check Python version: `python --version` (should be 3.11+)

### Can't connect to database
- Make sure migrations have run: `python manage.py migrate`
- Check disk space for SQLite database files

### Inter-service communication failing
- Verify service URLs in settings
- When using Docker: services use `http://[service-name]:8000`
- When local: services use `http://localhost:[port]`
- Check firewall settings

### Port conflicts
- Change port in `docker-compose.yml` or `manage.py runserver` command
- Kill existing process: `kill -9 [PID]` (Unix) or `taskkill /PID [PID]` (Windows)

## Development Tips

### Running Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Superuser (for admin panel)
```bash
python manage.py createsuperuser
```

### Accessing Django Admin
- URL: http://localhost:8001/admin/
- Login with superuser credentials

### Rebuilding Docker Images
```bash
docker-compose build --no-cache
docker-compose up -d
```

### Clearing Docker Environment
```bash
docker-compose down -v  # Removes volumes too
docker system prune
```

## Project Structure

```
bookstore-micro05/
├── api-gateway/
│   ├── manage.py
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── app/
│   └── api_gateway/settings.py
├── book-service/
├── cart-service/
├── customer-service/
├── order-service/
├── catalog-service/
├── ship-service/
├── pay-service/
├── staff-service/
├── manager-service/
├── comment-rate-service/
├── recommender-ai-service/
├── docker-compose.yml
├── ARCHITECTURE.md
├── API_DOCUMENTATION.md
└── README.md (this file)
```

## Key Features

✅ 12 independent microservices
✅ RESTful APIs using Django REST Framework
✅ Independent databases per service
✅ Inter-service HTTP communication
✅ Docker containerization
✅ Complete shopping workflow
✅ Order management
✅ Payment processing
✅ Shipping tracking
✅ Book reviews and ratings
✅ Recommendation engine
✅ API Gateway with routing
✅ Health check endpoint

## Next Steps

1. Explore the API using the endpoints in API_DOCUMENTATION.md
2. Check ARCHITECTURE.md for system design details
3. Look at individual service models and views for deeper understanding
4. Try implementing additional features like authentication
5. Set up a CI/CD pipeline with Jenkins or GitHub Actions

## Support

For issues or questions:
1. Check logs: `docker-compose logs [service-name]`
2. Review API_DOCUMENTATION.md for endpoint details
3. Check ARCHITECTURE.md for system design
4. Verify service connectivity with health check endpoint

---

**Happy Coding!** 🚀
