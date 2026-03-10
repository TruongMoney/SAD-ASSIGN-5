# BookStore Microservices Frontend

A Flask-based web frontend for the BookStore microservices architecture. This application provides a complete user interface for browsing books, managing shopping carts, placing orders, and reviewing products.

## Features

- **User Registration & Authentication**: Simple customer registration with session management
- **Book Browsing**: Search and browse the complete book catalog
- **Shopping Cart**: Add/remove items and manage quantities
- **Checkout**: Multiple payment and shipping method options
- **Order Management**: View order history and status
- **Reviews & Ratings**: Read and write product reviews with star ratings
- **Recommendations**: Get AI-powered book recommendations
- **Customer Profile**: View account information

## Architecture

```
Frontend (Flask) on port 3000
    ↓
API Gateway (Django) on port 8000
    ↓
Microservices (12 services on ports 8001-8011)
```

## Setup & Running

### Local Development

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   python app.py
   ```

3. **Access the frontend**:
   - Open browser: `http://localhost:3000`

### Docker Setup

1. **Build and run with Docker Compose** (from project root):
   ```bash
   docker-compose up --build frontend
   ```

2. **Access the frontend**:
   - Open browser: `http://localhost:3000`

## Project Structure

```
frontend/
├── app.py                      # Flask application with all routes
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker container configuration
├── templates/                  # Jinja2 HTML templates
│   ├── base.html              # Base template with navigation
│   ├── index.html             # Home page
│   ├── register.html          # Customer registration
│   ├── books.html             # Book catalog and search
│   ├── cart.html              # Shopping cart
│   ├── checkout.html          # Order checkout
│   ├── orders.html            # Order history
│   ├── reviews.html           # Reviews and ratings
│   ├── recommendations.html   # Personalized recommendations
│   └── profile.html           # Customer profile
└── static/                    # Static files
    ├── css/
    │   └── style.css          # Main stylesheet
    └── js/
        └── app.js             # Main JavaScript with API calls
```

## Flask Routes (Port 3000)

### Public Routes
- `GET /` - Home page
- `GET /register` - Registration form
- `POST /register` - Register new customer
- `GET /books` - Browse all books
- `GET /logout` - Logout

### Authenticated Routes
- `GET /cart` - Shopping cart
- `GET /checkout` - Checkout page
- `POST /checkout` - Place order
- `GET /orders` - Order history
- `GET /reviews` - Reviews
- `GET /profile` - Customer profile

### API Proxy Endpoints (for AJAX)
- `GET /api/books` - List all books
- `GET /api/books/<id>` - Get single book details
- `POST/DELETE /api/cart` - Cart operations
- `GET/POST /api/reviews` - Review operations
- `GET /api/orders` - Get customer orders
- `GET/POST /api/recommendations` - Recommendation operations
- `GET /api/customer` - Get customer info

## API Gateway Integration

The frontend communicates with the backend through an API Gateway on port 8000. The gateway provides:

- Unified API endpoint for all 12 microservices
- Request routing and aggregation
- Service discovery
- Health checking

All frontend API calls go to: `http://api-gateway:8000/api`

## Authentication Flow

1. User registers with name and email
2. Session is created with `customer_id`
3. All subsequent requests validated via session
4. Login-required pages redirect to registration if not authenticated

## Frontend Features

### Books Page
- Display all available books in grid layout
- Search functionality by title or author
- Modal for detailed book view
- Add to cart with quantity selection

### Shopping Cart
- View all cart items
- Modify quantities
- Remove items
- See running total and item count

### Checkout Page
- Select payment method (4 options):
  - Credit Card
  - Bank Transfer
  - PayPal
  - Cash on Delivery
- Select shipping method (3 options):
  - Standard (5 days) - Free
  - Express (2 days) - $5
  - Overnight (1 day) - $15

### Reviews & Ratings
- View all product reviews
- Submit new reviews with 1-5 star rating
- Filter reviews by book

### Recommendations
- Generate personalized recommendations
- View match percentage
- Direct link to book details

## Styling

The application uses a modern, responsive CSS design with:
- Mobile-first breakpoints at 768px
- Grid and Flexbox layouts
- Color scheme: Blues (#3498db), Grays, and Accent colors
- Consistent component library (buttons, cards, forms)

## JavaScript (app.js)

Provides utility functions for:
- API communication with error handling
- Form validation
- Notifications (success/error alerts)
- Modal management
- Price formatting

## Development Notes

### Session Management
- Sessions stored in Flask's default in-memory session store
- Persistent across requests for same browser
- 24-hour timeout

### Error Handling
- 401 responses redirect to registration
- API errors logged to browser console
- User-friendly error messages displayed

### CORS & Cross-Origin
- Frontend on port 3000, backend on port 8000
- API Gateway handles CORS headers
- Credentials sent with requests

## Performance Considerations

- CSS is minified and inline-loaded
- JavaScript is asynchronously loaded
- Images lazy-loaded where applicable
- Database queries optimized at service level

## Security

- Secret key configured for session encryption
- HTTPS recommended for production
- Input validation on both client and server
- SQL injection prevention through ORM

## Troubleshooting

### Frontend Won't Connect to API
1. Ensure API Gateway is running on port 8000
2. Check API_BASE environment variable
3. Verify Docker network configuration

### Session Lost
1. Clear browser cookies
2. Check session timeout settings
3. Verify SECRET_KEY is consistent

### Static Files Not Loading
1. Clear browser cache
2. Verify static file path in Flask
3. Check CSS/JS file permissions

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Future Improvements

- User password authentication
- Advanced product filtering
- Wishlist/favorites
- Payment integration
- Real-time notifications
- Admin dashboard
- Product image uploads
