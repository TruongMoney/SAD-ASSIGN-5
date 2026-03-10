#!/bin/bash

# Script to populate sample data into the BookStore microservices

echo "🔄 Populating sample data..."

# Run migrations first
echo "📦 Running migrations..."
docker-compose exec -T book-service python manage.py migrate

# Populate books
echo "📚 Adding sample books..."
docker-compose exec -T book-service python manage.py populate_books

echo "✅ Sample data population complete!"
echo ""
echo "The system now contains:"
echo "✓ 12 sample books with details"
echo "✓ Ready for registration and shopping"
echo ""
echo "Next steps:"
echo "1. Open http://localhost:3000"
echo "2. Register with your email"
echo "3. Browse the books"
echo "4. Place an order"
