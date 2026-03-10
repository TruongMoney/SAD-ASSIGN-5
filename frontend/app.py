from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import requests
import os
from functools import wraps
from datetime import timedelta

app = Flask(__name__)
app.secret_key = 'bookstore-secret-key-2024'
app.permanent_session_lifetime = timedelta(hours=24)

# API Gateway URL - localhost for local dev; override via env in Docker
API_BASE = os.environ.get('API_BASE', 'http://localhost:8000/api')


def _extract_error_message(payload):
    if isinstance(payload, str):
        return payload
    if isinstance(payload, list) and payload:
        first = payload[0]
        return first if isinstance(first, str) else str(first)
    if isinstance(payload, dict):
        if 'error' in payload and isinstance(payload['error'], str):
            return payload['error']
        if 'message' in payload and isinstance(payload['message'], str):
            return payload['message']
        for value in payload.values():
            message = _extract_error_message(value)
            if message:
                return message
    return 'Unknown error'


def _request_gateway(method, path, **kwargs):
    bases = [API_BASE, 'http://localhost:8000/api', 'http://api-gateway:8000/api']
    seen = set()
    unique_bases = []
    for base in bases:
        if base not in seen:
            unique_bases.append(base)
            seen.add(base)

    last_error = None
    for base in unique_bases:
        try:
            return requests.request(method, f"{base}{path}", timeout=5, **kwargs)
        except Exception as exc:
            last_error = exc

    raise last_error if last_error else Exception('Gateway request failed')

# Helper function to get headers
def get_headers():
    return {'Content-Type': 'application/json'}

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'customer_id' not in session:
            return redirect(url_for('register'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Customer registration"""
    if request.method == 'POST':
        data = request.get_json()
        try:
            response = _request_gateway(
                'POST',
                '/customers/',
                json={'name': data['name'], 'email': data['email']},
                headers=get_headers()
            )
            if response.status_code == 201:
                customer = response.json()
                session['customer_id'] = customer['id']
                session['customer_name'] = customer['name']
                session.permanent = True
                return jsonify({'success': True, 'message': 'Registration successful!'})
            else:
                payload = response.json() if response.content else {'error': 'Registration failed'}
                return jsonify({'success': False, 'error': _extract_error_message(payload)}), response.status_code
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500
    
    return render_template('register.html')

@app.route('/books')
def books():
    """Browse books"""
    return render_template('books.html')

@app.route('/books/<int:book_id>')
def book_detail(book_id):
    """Book detail page"""
    return render_template('book_detail.html', book_id=book_id)

@app.route('/cart')
@login_required
def cart():
    """View shopping cart"""
    return render_template('cart.html')

@app.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    """Checkout and order"""
    if request.method == 'POST':
        data = request.get_json()
        customer_id = session['customer_id']
        
        try:
            # Get cart items
            cart_response = _request_gateway(
                'GET', f'/carts/{customer_id}/',
                headers=get_headers()
            )
            cart_data = cart_response.json()
            
            if not cart_data.get('items'):
                return jsonify({'success': False, 'error': 'Cart is empty'})
            
            # Get book details for pricing
            items = []
            total = 0
            for item in cart_data['items']:
                book_response = _request_gateway(
                    'GET', f'/books/{item["book_id"]}/',
                    headers=get_headers()
                )
                book = book_response.json()
                item_total = float(book['price']) * item['quantity']
                items.append({
                    'book_id': item['book_id'],
                    'quantity': item['quantity'],
                    'price': float(book['price'])
                })
                total += item_total
            
            # Create order
            order_response = _request_gateway(
                'POST', '/orders/',
                json={'customer_id': customer_id, 'items': items},
                headers=get_headers()
            )
            
            if order_response.status_code == 201:
                order = order_response.json()
                
                # Checkout with payment and shipping
                checkout_response = _request_gateway(
                    'POST', f'/orders/{order["id"]}/checkout/',
                    json={
                        'payment_method': data['payment_method'],
                        'shipping_method': data['shipping_method']
                    },
                    headers=get_headers()
                )
                
                if checkout_response.status_code == 200:
                    return jsonify({
                        'success': True,
                        'message': 'Order placed successfully!',
                        'order_id': order['id']
                    })
            
            return jsonify({'success': False, 'error': f'Order creation failed (status {order_response.status_code}): {order_response.text[:200]}'})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)})
    
    return render_template('checkout.html')

@app.route('/orders')
@login_required
def orders():
    """View my orders"""
    return render_template('orders.html')

@app.route('/orders/<int:order_id>')
@login_required
def order_detail(order_id):
    """View order detail page"""
    return render_template('order_detail.html', order_id=order_id)

@app.route('/reviews')
def reviews():
    """View and add reviews"""
    return render_template('reviews.html')

@app.route('/recommendations')
@login_required
def recommendations():
    """View recommendations"""
    return render_template('recommendations.html')

@app.route('/profile')
@login_required
def profile():
    """View customer profile"""
    return render_template('profile.html')

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('index'))

# API endpoints for frontend
@app.route('/api/books', methods=['GET'])
def api_get_books():
    """Get all books"""
    try:
        response = _request_gateway('GET', '/books/', headers=get_headers())
        payload = response.json()
        if isinstance(payload, list):
            return jsonify(payload), response.status_code
        if isinstance(payload, dict):
            if isinstance(payload.get('results'), list):
                return jsonify(payload['results']), response.status_code
            if isinstance(payload.get('books'), list):
                return jsonify(payload['books']), response.status_code
            if isinstance(payload.get('items'), list):
                return jsonify(payload['items']), response.status_code
            return jsonify([]), response.status_code
        return jsonify([]), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/books/<int:book_id>', methods=['GET'])
def api_get_book(book_id):
    """Get single book"""
    try:
        response = _request_gateway('GET', f'/books/{book_id}/', headers=get_headers())
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cart', methods=['GET', 'POST', 'DELETE'])
def api_cart():
    """Cart operations"""
    if 'customer_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    customer_id = session['customer_id']
    
    try:
        if request.method == 'GET':
            response = requests.get(
                f'{API_BASE}/carts/{customer_id}/',
                headers=get_headers()
            )
            return jsonify(response.json())
        
        elif request.method == 'POST':
            data = request.get_json()
            response = requests.post(
                f'{API_BASE}/carts/add-item/',
                json={
                    'customer_id': customer_id,
                    'book_id': data['book_id'],
                    'quantity': data.get('quantity', 1)
                },
                headers=get_headers()
            )
            return jsonify(response.json()), response.status_code
        
        elif request.method == 'DELETE':
            data = request.get_json()
            response = requests.delete(
                f'{API_BASE}/carts/{customer_id}/{data["book_id"]}/remove/',
                headers=get_headers()
            )
            return jsonify({'success': True}), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reviews', methods=['GET', 'POST'])
def api_reviews():
    """Review operations"""
    try:
        if request.method == 'GET':
            book_id = request.args.get('book_id')
            if book_id:
                response = _request_gateway('GET', f'/books/{book_id}/rating/', headers=get_headers())
            else:
                response = _request_gateway('GET', '/reviews/', headers=get_headers())
            return jsonify(response.json()), response.status_code
        
        elif request.method == 'POST':
            if 'customer_id' not in session:
                return jsonify({'error': 'Not logged in'}), 401
            
            data = request.get_json()
            data['customer_id'] = session['customer_id']
            response = _request_gateway('POST', '/reviews/', json=data, headers=get_headers())
            return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders', methods=['GET'])
def api_orders():
    """Get customer orders"""
    if 'customer_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        response = _request_gateway(
            'GET', f'/orders/?customer_id={session["customer_id"]}',
            headers=get_headers()
        )
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/<int:order_id>', methods=['GET'])
def api_order_detail(order_id):
    """Get single order details"""
    if 'customer_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    try:
        response = _request_gateway('GET', f'/orders/{order_id}/', headers=get_headers())
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations', methods=['GET', 'POST'])
def api_recommendations():
    """Recommendations"""
    if 'customer_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        if request.method == 'GET':
            response = _request_gateway(
                'GET', f'/recommendations/customer/{session["customer_id"]}/',
                headers=get_headers()
            )
            return jsonify(response.json()), response.status_code
        
        elif request.method == 'POST':
            response = _request_gateway(
                'POST', '/recommendations/generate/',
                json={'customer_id': session['customer_id']},
                headers=get_headers()
            )
            return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/customer')
def api_customer():
    """Get current customer info"""
    if 'customer_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    return jsonify({
        'id': session['customer_id'],
        'name': session.get('customer_name', ''),
        'email': session.get('customer_email', '')
    })


# ---- Staff portal ----

STAFF_PIN = os.environ.get('STAFF_PIN', '1234')

def staff_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'staff_logged_in' not in session:
            return redirect(url_for('staff_login'))
        return f(*args, **kwargs)
    return decorated

@app.route('/staff')
def staff_index():
    return redirect(url_for('staff_login'))

@app.route('/staff/login', methods=['GET', 'POST'])
def staff_login():
    if session.get('staff_logged_in'):
        return redirect(url_for('staff_dashboard'))
    if request.method == 'POST':
        data = request.get_json() or request.form
        email = (data.get('email') or '').strip().lower()
        pin   = (data.get('pin')   or '').strip()
        if pin == STAFF_PIN and email:
            # Optionally verify email exists in staff-service (best-effort)
            session['staff_logged_in'] = True
            session['staff_email'] = email
            if request.is_json:
                return jsonify({'success': True})
            return redirect(url_for('staff_dashboard'))
        if request.is_json:
            return jsonify({'success': False, 'error': 'Invalid credentials'}), 401
        return render_template('staff_login.html', error='Invalid email or PIN')
    return render_template('staff_login.html')

@app.route('/staff/logout')
def staff_logout():
    session.pop('staff_logged_in', None)
    session.pop('staff_email', None)
    return redirect(url_for('staff_login'))

@app.route('/staff/dashboard')
@staff_required
def staff_dashboard():
    return render_template('staff_dashboard.html')


# ---- Publisher API proxies ----

@app.route('/api/publishers', methods=['GET'])
@app.route('/api/publishers/', methods=['GET'])
def api_publishers_list():
    try:
        response = _request_gateway('GET', '/publishers/', headers=get_headers())
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/publishers', methods=['POST'])
@app.route('/api/publishers/', methods=['POST'])
def api_publishers_create():
    try:
        data = request.get_json()
        response = _request_gateway('POST', '/publishers/', json=data, headers=get_headers())
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/publishers/<int:pub_id>', methods=['GET', 'PUT', 'DELETE'])
def api_publisher_detail(pub_id):
    try:
        if request.method == 'GET':
            response = _request_gateway('GET', f'/publishers/{pub_id}/', headers=get_headers())
            return jsonify(response.json()), response.status_code
        elif request.method == 'PUT':
            data = request.get_json()
            response = _request_gateway('PUT', f'/publishers/{pub_id}/', json=data, headers=get_headers())
            return jsonify(response.json()), response.status_code
        elif request.method == 'DELETE':
            response = _request_gateway('DELETE', f'/publishers/{pub_id}/', headers=get_headers())
            return ('', 204) if response.status_code == 204 else (jsonify({}), response.status_code)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ---- Book CRUD (for staff) ----

@app.route('/api/books/<int:book_id>', methods=['PUT'])
def api_update_book(book_id):
    try:
        data = request.get_json()
        response = _request_gateway('PUT', f'/books/{book_id}/', json=data, headers=get_headers())
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def api_delete_book(book_id):
    try:
        response = _request_gateway('DELETE', f'/books/{book_id}/', headers=get_headers())
        return ('', 204) if response.status_code == 204 else (jsonify({}), response.status_code)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/books', methods=['POST'])
@app.route('/api/books/', methods=['POST'])
def api_create_book():
    try:
        data = request.get_json()
        response = _request_gateway('POST', '/books/', json=data, headers=get_headers())
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ---- Staff order management ----

@app.route('/api/staff/orders', methods=['GET'])
@staff_required
def api_staff_orders():
    try:
        response = _request_gateway('GET', '/orders/', headers=get_headers())
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/staff/orders/<int:order_id>/status', methods=['PUT'])
@staff_required
def api_staff_order_status(order_id):
    try:
        data = request.get_json()
        response = _request_gateway('PUT', f'/orders/{order_id}/', json=data, headers=get_headers())
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=3000)
