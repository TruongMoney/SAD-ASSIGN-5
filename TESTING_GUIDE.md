# 🧪 Quick Testing Guide - BookStore Frontend

## Start the System

```bash
cd /Users/truong/year4semester2/SAD/ASSIGNMENT_5/bookstore-micro05
docker-compose up -d
```

Wait 30 seconds for all services to start, then open:
**http://localhost:3000**

---

## Test Sequence (10-15 minutes)

### 1. **Home Page Test** (30 seconds)
- [ ] Open http://localhost:3000
- [ ] See "Welcome to BookStore" header
- [ ] See featured books grid
- [ ] See navigation bar with "Books" and "Register"
- [ ] Verify responsive design (try resizing browser)

### 2. **Registration Test** (1 minute)
- [ ] Click "Register" or "Register" button
- [ ] Enter your name: `John Customer`
- [ ] Enter your email: `john@example.com`
- [ ] Click "Register"
- [ ] See success message
- [ ] Page redirects to Books

### 3. **Book Browsing Test** (2 minutes)
- [ ] See grid of books with title, author, price, stock
- [ ] Type in search box: `python`
- [ ] Click Search (or filter happens automatically)
- [ ] See filtered results
- [ ] Click "View Details" on any book
- [ ] Modal opens with book info
- [ ] See quantity input box
- [ ] Increase quantity to 2
- [ ] Add to Cart

### 4. **Shopping Cart Test** (2 minutes)
- [ ] Click "Cart" in navbar
- [ ] See your added book with quantity 2
- [ ] See total items: 2
- [ ] See total price calculated
- [ ] Change quantity to 3
- [ ] See total update
- [ ] Try adding another book from earlier search
- [ ] Click "Continue Shopping"

### 5. **Add More Items** (1 minute)
- [ ] Go back to Books
- [ ] Search for another book (e.g., "java")
- [ ] Click "View Details"
- [ ] Set quantity to 1
- [ ] Add to Cart
- [ ] Go back to Cart
- [ ] See multiple items listed

### 6. **Checkout Test** (2 minutes)
- [ ] From Cart, click "Proceed to Checkout"
- [ ] See Order Summary on right side
- [ ] Select Payment Method:
  - [ ] Try "Credit Card"
  - [ ] Try "PayPal"
  - [ ] Choose one (e.g., "Credit Card")
- [ ] Select Shipping Method:
  - [ ] See "Standard Shipping (5 days) - FREE"
  - [ ] See "Express Shipping (2 days) - $5.00"
  - [ ] See "Overnight Shipping (1 day) - $15.00"
  - [ ] Choose "Express"
- [ ] See total update with shipping cost
- [ ] Click "Place Order"
- [ ] See success message with Order ID
- [ ] Redirects to "My Orders"

### 7. **Order History Test** (1 minute)
- [ ] See your order listed
- [ ] See Order ID, Date, Status, Total
- [ ] See number of items
- [ ] Click "View Details" (optional)

### 8. **Reviews Test** (2 minutes)
- [ ] Click "Reviews" in navbar
- [ ] See form to "Add Your Review"
- [ ] Click "Select Book" dropdown
- [ ] Choose a book
- [ ] Select rating (5 stars is default)
- [ ] Write comment: "Great book!"
- [ ] Click "Submit Review"
- [ ] See success message
- [ ] See your review appear in the list
- [ ] See other reviews (if any)

### 9. **Recommendations Test** (1 minute)
- [ ] Click "Recommendations" in navbar
- [ ] Might see "No recommendations yet"
- [ ] Click "Generate New Recommendations"
- [ ] See loading
- [ ] See recommended books with match percentages
- [ ] Click "View" to go to book details

### 10. **Profile Test** (30 seconds)
- [ ] Click "Profile" in navbar
- [ ] See your name, email, customer ID
- [ ] See quick navigation links
- [ ] Click any link to navigate

### 11. **Responsive Design Test** (1 minute)
- [ ] Resize browser to mobile size (375px wide)
- [ ] Verify all pages still work
- [ ] Check navigation is accessible
- [ ] Verify buttons are clickable
- [ ] Check text is readable

### 12. **Session Persistence Test** (1 minute)
- [ ] You're currently logged in
- [ ] Refresh the page (F5)
- [ ] You're still logged in ✅
- [ ] Click "Logout"
- [ ] See "Books" but no "Cart" link
- [ ] Try accessing /cart directly
- [ ] Should redirect to register
- [ ] Click Register to log in again

---

## Expected Results

### When Everything Works ✅
- [ ] Register successful → cart created immediately
- [ ] Browse books instantly loaded
- [ ] Search filters work in real-time
- [ ] Book details modal appears
- [ ] Add to cart shows success message
- [ ] Cart totals calculate correctly
- [ ] Checkout form displays all options
- [ ] Order placement succeeds with ID
- [ ] Order appears in history
- [ ] Reviews submit successfully
- [ ] Recommendations generate
- [ ] Profile shows correct information
- [ ] Responsive design works at all sizes

### If Something Doesn't Work 🔧

#### API Not Responding
- Check if docker-compose services are running: `docker-compose ps`
- Check logs: `docker-compose logs api-gateway`
- Restart services: `docker-compose restart`

#### Frontend Won't Load
- Check if frontend container is running: `docker-compose logs frontend`
- Clear browser cache (Ctrl+Shift+Delete)
- Try incognito/private window

#### Session Lost
- Clear cookies and try again
- Session timeout is 24 hours
- Logout + Register again

#### Cart/Orders Not Showing
- Make sure you registered first
- Check browser console for errors (F12)
- Refresh page

---

## Detailed Feature Tests

### Search Functionality
```
1. Go to Books page
2. Books appear in grid
3. Type "python" in search
4. Results filter (may happen instantly)
5. Type "django"
6. Results update
7. Clear search
8. All books show again
```

### Cart Logic
```
1. Add Book A (qty 1)
2. Total items: 1, price: $X
3. Add Book B (qty 2)
4. Total items: 3, price: $X + $Y*2
5. Change qty to 1
6. Reload page
7. Changes persist
```

### Checkout Payment Options
```
- Credit Card ✓
- Bank Transfer ✓
- PayPal ✓
- Cash on Delivery ✓
```

### Checkout Shipping Options
```
- Standard (5 days) - FREE ✓
- Express (2 days) - $5.00 ✓
- Overnight (1 day) - $15.00 ✓
```

### Order Status
Orders show status with color:
- Pending (orange)
- Paid (green)
- Shipped (blue)
- Delivered (green)

---

## Performance Expectations

| Action | Expected Time |
|--------|----------------|
| Page Load | < 2 seconds |
| Book Search | < 1 second |
| Add to Cart | < 1 second |
| Checkout | < 2 seconds |
| Place Order | < 2 seconds |
| Review Submit | < 1 second |
| Recommendations Load | < 3 seconds |

---

## Test Data to Use

### Sample Registration
```
Name: John Smith
Email: john@example.com
```

### Sample Review
```
Rating: 5 stars ⭐⭐⭐⭐⭐
Comment: "Excellent book! Highly recommended."
```

### Sample Book Search Terms
- "python"
- "java"
- "django"
- "web"
- "database"

---

## Browser Compatibility

Test with:
- [ ] Chrome/Edge (latest)
- [ ] Firefox (latest)
- [ ] Safari (if using macOS)
- [ ] Mobile browser (use developer tools)

---

## Troubleshooting Quick Fixes

| Issue | Fix |
|-------|-----|
| "Cannot connect to API" | Wait 30 more seconds, then refresh |
| "Page won't load" | Clear cache: Ctrl+Shift+Delete |
| "Session expired" | Click Logout then Register again |
| "Books don't show" | Check console (F12), look for errors |
| "Cart not working" | Make sure you're registered |
| "Checkout hangs" | Check internet, refresh page |

---

## System Status Check

### Health Endpoints
```bash
# Check API Gateway
curl http://localhost:8000/api/health/

# Check all services
curl http://localhost:8000/api/services/

# Get book count
curl http://localhost:8000/api/books/ | grep -c '"id"'
```

### Docker Status
```bash
# See all containers
docker-compose ps

# See all services running
# Expected: 13 containers (12 backend + 1 frontend)
```

---

## Load Test (Advanced)

Try adding 10+ items to cart:
- Go to Books
- Add quantity 10 for one book
- See if total calculates correctly
- Add more books
- See if cart performance is acceptable

---

## Database Verification (Advanced)

Each service has its own database:
```bash
# Check book service database
docker-compose exec book-service python manage.py dbshell

# See all tables
.tables

# Count books
SELECT COUNT(*) FROM app_book;
```

---

## Complete Test Checklist

```
REGISTRATION
[ ] Register new user
[ ] Email accepted
[ ] Session created
[ ] Cart auto-created

BROWSING
[ ] See all books
[ ] Search works
[ ] Modal opens
[ ] Quantity selectable

CART
[ ] Items add correctly
[ ] Quantities update
[ ] Remove works
[ ] Total calculates
[ ] Page refresh persists

CHECKOUT
[ ] All payment opts show
[ ] All shipping opts show
[ ] Price calculation
[ ] Order confirmation
[ ] Order ID provided

ORDERS
[ ] Order shows up
[ ] Status correct
[ ] Total matches
[ ] Date correct

REVIEWS
[ ] Form appears
[ ] Dropdown loads books
[ ] Star rating works
[ ] Comment field works
[ ] Submit succeeds
[ ] Review appears in list

RECOMMENDATIONS
[ ] Generate works
[ ] Books appear
[ ] Score shows
[ ] Links work

PROFILE
[ ] Info displayed
[ ] Name correct
[ ] Email correct
[ ] ID correct

RESPONSIVE
[ ] Mobile view works
[ ] Tablet view works
[ ] Desktop view works
[ ] All buttons clickable

SESSION
[ ] Login persists
[ ] Logout works
[ ] Protected pages redirect
```

---

## Quick Access Links

Once system is running:

| Page | URL |
|------|-----|
| Home | http://localhost:3000/ |
| Books | http://localhost:3000/books |
| Cart | http://localhost:3000/cart |
| Checkout | http://localhost:3000/checkout |
| Orders | http://localhost:3000/orders |
| Reviews | http://localhost:3000/reviews |
| Recommendations | http://localhost:3000/recommendations |
| Profile | http://localhost:3000/profile |
| Register | http://localhost:3000/register |
| Logout | http://localhost:3000/logout |

---

## Summary

This testing guide covers:
✅ All main features
✅ User journeys
✅ Edge cases
✅ Responsive design
✅ Troubleshooting

Expected result: **Full working BookStore system**

Time to complete all tests: **10-15 minutes**

**Status: Ready to Test!** 🚀
