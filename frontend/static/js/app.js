// Main Application JavaScript

// API Base URL - should point to API Gateway
const API_BASE = 'http://localhost:8000/api';

// Utility function to make API calls
async function apiCall(endpoint, options = {}) {
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
        }
    };

    const config = { ...defaultOptions, ...options };

    try {
        const response = await fetch(endpoint, config);
        
        if (response.status === 401) {
            // Redirect to register if unauthorized
            window.location.href = '/register';
            return null;
        }

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('API Call Error:', error);
        throw error;
    }
}

// Load books from API
async function loadBooks() {
    try {
        const books = await apiCall(`${API_BASE}/books/`);
        return books;
    } catch (error) {
        console.error('Error loading books:', error);
        return [];
    }
}

// Load book by ID
async function loadBook(bookId) {
    try {
        const book = await apiCall(`${API_BASE}/books/${bookId}/`);
        return book;
    } catch (error) {
        console.error('Error loading book:', error);
        return null;
    }
}

// Load cart
async function loadCart() {
    try {
        const response = await fetch('/api/cart');
        if (!response.ok) {
            throw new Error('Failed to load cart');
        }
        return await response.json();
    } catch (error) {
        console.error('Error loading cart:', error);
        return { items: [] };
    }
}

// Add to cart
async function addToCart(bookId, quantity = 1) {
    try {
        const response = await fetch('/api/cart', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ book_id: bookId, quantity })
        });

        if (!response.ok) {
            throw new Error('Failed to add to cart');
        }

        return await response.json();
    } catch (error) {
        console.error('Error adding to cart:', error);
        throw error;
    }
}

// Remove from cart
async function removeFromCart(bookId) {
    try {
        const response = await fetch('/api/cart', {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ book_id: bookId })
        });

        if (!response.ok) {
            throw new Error('Failed to remove from cart');
        }

        return await response.json();
    } catch (error) {
        console.error('Error removing from cart:', error);
        throw error;
    }
}

// Register customer
async function registerCustomer(name, email) {
    try {
        const response = await fetch('/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name, email })
        });

        const data = await response.json();

        if (!data.success) {
            throw new Error(data.error || 'Registration failed');
        }

        return data;
    } catch (error) {
        console.error('Error registering:', error);
        throw error;
    }
}

// Load orders
async function loadOrders() {
    try {
        const response = await fetch('/api/orders');
        if (!response.ok) {
            throw new Error('Failed to load orders');
        }
        return await response.json();
    } catch (error) {
        console.error('Error loading orders:', error);
        return [];
    }
}

// Create order/checkout
async function createOrder(paymentMethod, shippingMethod) {
    try {
        const response = await fetch('/checkout', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                payment_method: paymentMethod,
                shipping_method: shippingMethod
            })
        });

        const data = await response.json();

        if (!data.success) {
            throw new Error(data.error || 'Order creation failed');
        }

        return data;
    } catch (error) {
        console.error('Error creating order:', error);
        throw error;
    }
}

// Load reviews
async function loadReviews() {
    try {
        const response = await fetch('/api/reviews');
        if (!response.ok) {
            throw new Error('Failed to load reviews');
        }
        return await response.json();
    } catch (error) {
        console.error('Error loading reviews:', error);
        return [];
    }
}

// Add review
async function addReview(bookId, rating, comment) {
    try {
        const response = await fetch('/api/reviews', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                book_id: bookId,
                rating,
                comment
            })
        });

        if (!response.ok) {
            throw new Error('Failed to add review');
        }

        return await response.json();
    } catch (error) {
        console.error('Error adding review:', error);
        throw error;
    }
}

// Load recommendations
async function loadRecommendations() {
    try {
        const response = await fetch('/api/recommendations');
        if (!response.ok) {
            throw new Error('Failed to load recommendations');
        }
        return await response.json();
    } catch (error) {
        console.error('Error loading recommendations:', error);
        return [];
    }
}

// Generate recommendations
async function generateRecommendations() {
    try {
        const response = await fetch('/api/recommendations', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });

        if (!response.ok) {
            throw new Error('Failed to generate recommendations');
        }

        return await response.json();
    } catch (error) {
        console.error('Error generating recommendations:', error);
        throw error;
    }
}

// Load customer info
async function loadCustomer() {
    try {
        const response = await fetch('/api/customer');
        if (!response.ok) {
            throw new Error('Failed to load customer info');
        }
        return await response.json();
    } catch (error) {
        console.error('Error loading customer info:', error);
        throw error;
    }
}

// Format price
function formatPrice(price) {
    return parseFloat(price).toFixed(2);
}

// Show notification
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type}`;
    notification.textContent = message;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(notification, container.firstChild);
        
        setTimeout(() => {
            notification.remove();
        }, 5000);
    }
}

// Close modal helper
function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
    }
}

// Open modal helper
function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'block';
    }
}

// Document ready
document.addEventListener('DOMContentLoaded', function() {
    // Initialize page-specific functionality
    initializePage();
});

// Initialize page-specific functionality
function initializePage() {
    const path = window.location.pathname;
    
    if (path === '/' || path.includes('books')) {
        // Books page specific initialization
        console.log('Books page loaded');
    } else if (path.includes('cart')) {
        // Cart page specific initialization
        console.log('Cart page loaded');
    } else if (path.includes('checkout')) {
        // Checkout page specific initialization
        console.log('Checkout page loaded');
    } else if (path.includes('orders')) {
        // Orders page specific initialization
        console.log('Orders page loaded');
    } else if (path.includes('reviews')) {
        // Reviews page specific initialization
        console.log('Reviews page loaded');
    } else if (path.includes('recommendations')) {
        // Recommendations page specific initialization
        console.log('Recommendations page loaded');
    } else if (path.includes('profile')) {
        // Profile page specific initialization
        console.log('Profile page loaded');
    }
}

// Handle form validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return true;
    
    const inputs = form.querySelectorAll('input[required], textarea[required], select[required]');
    
    for (let input of inputs) {
        if (!input.value.trim()) {
            input.focus();
            showNotification(`Please fill in the ${input.name || input.placeholder} field`, 'error');
            return false;
        }
    }
    
    return true;
}

// Export functions for use in templates
window.apiCall = apiCall;
window.loadBooks = loadBooks;
window.loadBook = loadBook;
window.loadCart = loadCart;
window.addToCart = addToCart;
window.removeFromCart = removeFromCart;
window.registerCustomer = registerCustomer;
window.loadOrders = loadOrders;
window.createOrder = createOrder;
window.loadReviews = loadReviews;
window.addReview = addReview;
window.loadRecommendations = loadRecommendations;
window.generateRecommendations = generateRecommendations;
window.loadCustomer = loadCustomer;
window.formatPrice = formatPrice;
window.showNotification = showNotification;
window.closeModal = closeModal;
window.openModal = openModal;
window.validateForm = validateForm;
