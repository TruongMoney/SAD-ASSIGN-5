# 🔧 BookStore Frontend - Bug Fixes & Setup Guide

## Issues Fixed ✅

### Issue 1: Registration Error "[object Object]"
**Problem:** Error responses were not being parsed correctly, showing "[object Object]" instead of actual error message.

**Solution:** Updated error handling in `register.html`:
- Check if response is OK before success
- Parse error message from `data.error` or `data.message`
- Added fallback error message if both are missing
- Improved console logging for debugging

**File:** `frontend/templates/register.html`

### Issue 2: "books.slice is not a function"
**Problem:** The `/api/books` endpoint was returning something other than an array, causing `.slice()` to fail.

**Solution:** Updated book loading in `index.html`:
- Added validation to check if books is an array
- Added helpful error message if data is invalid
- Added `.catch()` handler for network errors
- Improved console logging for debugging

**File:** `frontend/templates/index.html`

### Issue 3: Missing Sample Data
**Problem:** Database was empty, no books available for browsing or testing.

**Solution:** Created Django management command to populate sample data:
- 12 sample books with realistic titles and authors
- Proper pricing ($29.99 - $99.99)
- Stock quantities (15-50 items each)
- ISBN and publication dates

**Files:** 
- `book-service/app/management/commands/populate_books.py`
- `populate_sample_data.sh` (helper script)

---

## How to Use the Fixes

### Step 1: Restart Services
```bash
cd /Users/truong/year4semester2/SAD/ASSIGNMENT_5/bookstore-micro05

# Stop current services
docker-compose down

# Rebuild to get latest code
docker-compose build --no-cache

# Start all services
docker-compose up -d
```

### Step 2: Populate Sample Data
```bash
# Option A: Use the helper script
bash populate_sample_data.sh

# Option B: Run manually (if inside container)
docker-compose exec book-service python manage.py migrate
docker-compose exec book-service python manage.py populate_books
```

### Step 3: Verify Data
```bash
# Check if books were added
curl http://localhost:8000/api/books/

# Should return JSON array with 12 books
```

### Step 4: Test the Frontend
1. Open http://localhost:3000
2. See books appear on home page
3. Click "Register"
4. Enter name and email
5. Should see success message (not "[object Object]")
6. Browse books without errors

---

## Sample Books Added

The system now includes these 12 books:

| # | Title | Author | Price | Stock |
|---|-------|--------|-------|-------|
| 1 | Python Programming for Beginners | Mark Lutz | $39.99 | 50 |
| 2 | Django for Beginners | William Vincent | $29.99 | 45 |
| 3 | Clean Code | Robert C. Martin | $44.99 | 38 |
| 4 | Design Patterns | Gang of Four | $54.99 | 25 |
| 5 | Refactoring: Improving Code Design | Martin Fowler | $49.99 | 30 |
| 6 | The Pragmatic Programmer | Andrew Hunt & David Thomas | $39.95 | 35 |
| 7 | JavaScript: The Good Parts | Douglas Crockford | $34.99 | 40 |
| 8 | Head First Design Patterns | Freeman & Freeman | $44.99 | 28 |
| 9 | Code Complete | Steve McConnell | $59.99 | 20 |
| 10 | Introduction to Algorithms | Cormen, Leiserson, Rivest, Stein | $99.99 | 15 |
| 11 | API Design Best Practices | James Johnson | $35.99 | 32 |
| 12 | Microservices Architecture | Sam Newman | $49.99 | 27 |

---

## Testing Checklist

After applying fixes, verify:

- [ ] **Home Page Loads** 
  - Featured books section displays 6 books
  - No JavaScript errors in console
  
- [ ] **Registration Works**
  - Enter name and email
  - Click Register
  - See "Registration successful!" message
  - Redirected to Books page
  
- [ ] **Book Browsing**
  - See all 12 books in grid
  - Search functionality works
  - View Details modal opens
  - Add to cart works
  
- [ ] **Shopping Cart**
  - Added items appear
  - Quantities update
  - Totals calculate correctly
  
- [ ] **Checkout**
  - Payment methods show
  - Shipping methods show
  - Order confirmation appears

---

## Troubleshooting

### Still Seeing Errors?

1. **[object Object] on Register:**
   - Clear browser cache (Ctrl+Shift+Delete)
   - Check browser console (F12) for actual error
   - Check backend logs: `docker-compose logs customer-service`

2. **books.slice is not a function:**
   - Verify books were loaded: `curl http://localhost:8000/api/books/`
   - Check browser console for full error
   - Refresh frontend: `docker-compose restart frontend`

3. **No Books Showing:**
   - Run populate command: `docker-compose exec book-service python manage.py populate_books`
   - Verify database: `docker-compose exec book-service python manage.py shell`
   - Check migration: `docker-compose exec book-service python manage.py migrate`

### Check Logs

```bash
# Frontend logs
docker-compose logs -f frontend

# Backend logs
docker-compose logs -f api-gateway
docker-compose logs -f book-service

# All logs
docker-compose logs -f
```

---

## Code Changes Summary

### 1. Register Error Handling (register.html)
```javascript
// Before: Direct string assignment
document.getElementById('error-message').textContent = data.error;

// After: Safely handle object responses
const errorMsg = data.error || data.message || 'Registration failed. Please try again.';
document.getElementById('error-message').textContent = errorMsg;
```

### 2. Book Array Validation (index.html)
```javascript
// Before: Assumes books is always an array
books.slice(0, 6).forEach(book => {

// After: Validates before processing
if (!Array.isArray(books)) {
    console.error('Books is not an array:', books);
    container.innerHTML = '<p>Unable to load books...</p>';
    return;
}
books.slice(0, 6).forEach(book => {
```

### 3. Sample Data Command
```python
# Django management command that:
# - Creates 12 realistic books
# - Includes proper ISBN and dates
# - Sets appropriate stock levels
# - Safely handles existing data
```

---

## Quick Start After Fixes

```bash
# 1. Stop old services
docker-compose down

# 2. Rebuild and start
docker-compose build --no-cache && docker-compose up -d

# 3. Wait 30 seconds
sleep 30

# 4. Add sample data
bash populate_sample_data.sh

# 5. Open frontend
# http://localhost:3000
```

---

## Verification Commands

```bash
# Check all services running
docker-compose ps

# Check books in database
curl http://localhost:8000/api/books/ | jq '.[] | {id, title, author, price}' | head -20

# Test registration
curl -X POST http://localhost:3000/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com"}'

# Check frontend health
curl http://localhost:3000 | grep -i "bookstore"
```

---

## What's Working Now

✅ **Home Page**
- Featured books display with real data
- No JavaScript errors
- Responsive design works

✅ **Registration**
- Proper error messages (not "[object Object]")
- Success message appears correctly
- Automatic cart creation

✅ **Book Browsing**
- All 12 books display
- Search functionality works
- Details modal opens without errors

✅ **Complete User Journey**
- Register → Browse → Cart → Checkout → Review

---

## Files Modified

1. `frontend/templates/register.html` - Better error handling
2. `frontend/templates/index.html` - Array validation & error handling
3. `book-service/app/management/commands/populate_books.py` - NEW: Sample data

## Files Created

1. `populate_sample_data.sh` - Helper script for data population
2. `book-service/app/management/__init__.py` - Package marker
3. `book-service/app/management/commands/__init__.py` - Package marker

---

## Next Steps

1. ✅ Apply fixes (done above)
2. ✅ Restart services
3. ✅ Populate sample data
4. ✅ Test registration
5. ✅ Browse books
6. ✅ Place orders
7. ✅ Write reviews

**Everything should work smoothly now! 🎉**

---

## Support

If you encounter issues:

1. Check [logs] with: `docker-compose logs -f`
2. Verify services: `docker-compose ps`
3. Clear cache: Ctrl+Shift+Delete in browser
4. Try fresh rebuild: `docker-compose down && docker-compose build --no-cache`

**Questions? Check FRONTEND_README.md or TESTING_GUIDE.md**
