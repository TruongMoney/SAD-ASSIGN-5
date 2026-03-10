from django.core.management.base import BaseCommand
from app.models import Book

class Command(BaseCommand):
    help = 'Populate database with sample books'

    def handle(self, *args, **options):
        # Check if books already exist
        if Book.objects.exists():
            self.stdout.write(self.style.WARNING('Books already exist in database'))
            return

        sample_books = [
            {
                'title': 'Python Programming for Beginners',
                'author': 'Mark Lutz',
                'price': 39.99,
                'stock': 50
            },
            {
                'title': 'Django for Beginners',
                'author': 'William Vincent',
                'price': 29.99,
                'stock': 45
            },
            {
                'title': 'Clean Code',
                'author': 'Robert C. Martin',
                'price': 44.99,
                'stock': 38
            },
            {
                'title': 'Design Patterns',
                'author': 'Gang of Four',
                'price': 54.99,
                'stock': 25
            },
            {
                'title': 'Refactoring: Improving the Design of Existing Code',
                'author': 'Martin Fowler',
                'price': 49.99,
                'stock': 30
            },
            {
                'title': 'The Pragmatic Programmer',
                'author': 'Andrew Hunt & David Thomas',
                'price': 39.95,
                'stock': 35
            },
            {
                'title': 'JavaScript: The Good Parts',
                'author': 'Douglas Crockford',
                'price': 34.99,
                'stock': 40
            },
            {
                'title': 'Head First Design Patterns',
                'author': 'Freeman & Freeman',
                'price': 44.99,
                'stock': 28
            },
            {
                'title': 'Code Complete',
                'author': 'Steve McConnell',
                'price': 59.99,
                'stock': 20
            },
            {
                'title': 'Introduction to Algorithms',
                'author': 'Cormen, Leiserson, Rivest, Stein',
                'price': 99.99,
                'stock': 15
            },
            {
                'title': 'API Design Best Practices',
                'author': 'James Johnson',
                'price': 35.99,
                'stock': 32
            },
            {
                'title': 'Microservices Architecture',
                'author': 'Sam Newman',
                'price': 49.99,
                'stock': 27
            },
        ]

        created_count = 0
        for book_data in sample_books:
            book, created = Book.objects.get_or_create(
                title=book_data['title'],
                author=book_data['author'],
                defaults={
                    'price': book_data['price'],
                    'stock': book_data['stock']
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created: {book.title}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\n✓ Successfully created {created_count} books')
        )
