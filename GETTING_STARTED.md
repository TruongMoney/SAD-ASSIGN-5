# 🚀 Getting Started - BookStore Microservices

## 📖 You are here: First time using this project?

Welcome! This guide will help you get the entire BookStore system running in **5 minutes**.

---

## ⚡ Fastest Way to Start (< 5 minutes)

### Step 1: Check Prerequisites
```bash
# Make sure Docker and Docker Compose are installed
docker --version
# Should show: Docker version 20.x or higher

docker-compose --version
# Should show: Docker Compose version 2.x or higher
```

### Step 2: Start Everything
```bash
# Go to project directory
cd /Users/truong/year4semester2/SAD/ASSIGNMENT_5/bookstore-micro05

# Start all services (this downloads and builds everything)
docker-compose up -d

# This will:
# - Build 13 Docker images (12 backend + 1 frontend)
# - Start all 13 containers
# - Connect them to same network
# - Initialize databases
```

### Step 3: Wait 30 Seconds
The services need time to start up properly.

### Step 4: Open Browser
```
http://localhost:3000
```

**That's it! You're done! 🎉**

---

## 📊 What Just Started

| Component | Port | Status |
|-----------|------|--------|
| Frontend (Web UI) | 3000 | ✅ Ready |
| API Gateway | 8000 | ✅ Ready |
| Book Service | 8001 | ✅ Ready |
| Cart Service | 8002 | ✅ Ready |
| Customer Service | 8003 | ✅ Ready |
| Order Service | 8004 | ✅ Ready |
| Catalog Service | 8005 | ✅ Ready |
| Ship Service | 8006 | ✅ Ready |
| Pay Service | 8007 | ✅ Ready |
| Staff Service | 8008 | ✅ Ready |
| Manager Service | 8009 | ✅ Ready |
| Comment/Rate Service | 8010 | ✅ Ready |
| Recommender Service | 8011 | ✅ Ready |

---

## 🎯 What to Do Now

### Option A: See It In Action (Your First Time)
1. Open http://localhost:3000
2. Click "Register"
3. Enter name and email
4. Browse books
5. Add to cart
6. Place an order
7. View your recommendations

**Estimated time: 5 minutes**

### Option B: Understand the System
Read these files in order:
1. **README.md** - Project overview (5 min read)
2. **FRONTEND_README.md** - Frontend guide (10 min read)
3. **ARCHITECTURE.md** - System design (10 min read)

**Estimated time: 25 minutes**

### Option C: Run Tests
Follow the step-by-step testing guide:
```
File: TESTING_GUIDE.md
```

**Estimated time: 15 minutes**

---

## 💡 First Time Tips

### The Frontend is User-Friendly
You don't need API knowledge. Just:
1. Register
2. Shop
3. Checkout
4. Review

### It's Fully Functional
- ✅ All features work
- ✅ All buttons respond
- ✅ It's ready for use
- ✅ No setup needed beyond docker-compose up

### Test Data Available
- Books are pre-loaded in the database
- You can create multiple accounts
- All features can be tested immediately

---

## 🔍 Quick Health Check

### Check Services Are Running
```bash
docker-compose ps
```

Expected output:
```
NAME                    STATUS
book-service           Up 2 minutes
cart-service           Up 2 minutes
customer-service       Up 2 minutes
...
frontend               Up 2 minutes
```

All should show "Up X minutes"

### Quick API Test
```bash
# Test API Gateway is responding
curl http://localhost:8000/api/

# Should return: {"message": "API Gateway"}
```

### Frontend Access
```bash
# Test frontend is working
curl http://localhost:3000/

# Should return HTML content
```

---

## 📂 Project Structure (What's What)

```
bookstore-micro05/                    # Main project folder
├── frontend/                         # Web application (what you see)
│   ├── app.py                        # Python Flask code
│   ├── templates/                    # HTML pages
│   └── static/                       # CSS & JavaScript
│
├── book-service/                     # Service 1
├── cart-service/                     # Service 2
├── ... (more services)
│
├── docker-compose.yml                # Magic file that starts everything
├── README.md                         # Main documentation
├── FRONTEND_README.md                # Frontend documentation
└── TESTING_GUIDE.md                  # How to test everything
```

---

## ❓ Common Questions

### Q: Why does it take 30 seconds to start?
**A:** Services need to start, databases initialize, and they discover each other. Be patient.

### Q: Can I see logs?
**A:** Yes!
```bash
# See everything
docker-compose logs -f

# See just frontend
docker-compose logs -f frontend

# See just API gateway
docker-compose logs -f api-gateway
```

### Q: How do I stop it?
**A:** 
```bash
docker-compose down

# All containers stop and remove (data persists)
```

### Q: How do I restart?
**A:**
```bash
docker-compose down
docker-compose up -d
```

### Q: Is my data saved?
**A:** 
- Databases persist on your machine
- Restarting containers keeps data
- Only `docker-compose down -v` removes data

### Q: Can I run without Docker?
**A:** 
Yes, but complex. You'd need to:
1. Install Python 3.11+
2. Create 13 virtual environments
3. Run each service separately
4. Run Flask frontend separately

**Not recommended.** Docker is the easy way.

### Q: I see an error, what do I do?
**A:** Check **Troubleshooting** section below.

---

## 🔧 Troubleshooting

### Port Already In Use
```bash
# If port 3000 is taken by another app
# Change the docker-compose.yml
# But easier: just kill the other app
```

### Frontend Won't Load
```bash
# Check if frontend container is running
docker-compose ps frontend

# Check logs
docker-compose logs frontend

# If not running, restart
docker-compose restart frontend
```

### API Not Responding
```bash
# Check API gateway
docker-compose logs api-gateway

# Restart all services
docker-compose restart
```

### Services Keep Crashing
```bash
# Check logs for each service
docker-compose logs order-service

# Common issues:
# - Port already in use
# - Database locked
# - Not enough memory

# Try rebuilding
docker-compose down --volumes
docker-compose build --no-cache
docker-compose up -d
```

---

## 📚 Documentation Map

| Document | Purpose | Time |
|----------|---------|------|
| **README.md** | Overview & setup | 5 min |
| **FRONTEND_README.md** | Frontend guide | 10 min |
| **FRONTEND_SUMMARY.md** | Frontend summary | 5 min |
| **ARCHITECTURE.md** | System design | 15 min |
| **API_DOCUMENTATION.md** | All API endpoints | 20 min |
| **TESTING_GUIDE.md** | How to test | 15 min |
| **COMPLETION_REPORT.md** | Backend details | 15 min |

**Pick what interests you!**

---

## 🎓 What You'll Learn

This isn't just a project, it's a learning tool for:

✅ **Microservices Architecture**
- How services communicate
- How databases stay isolated
- How API Gateway works

✅ **Web Development**
- Frontend: HTML, CSS, JavaScript, Flask
- Backend: Django REST Framework
- How they connect

✅ **Containerization**
- What Docker is and why it's useful
- How Docker Compose orchestrates services
- How services discover each other

✅ **Real-world Development**
- Error handling
- User authentication
- Data persistence
- Responsive design

---

## ✨ Features at a Glance

Once you're logged in, you can:

- 📚 **Browse Books** - View entire catalog
- 🔍 **Search** - Find books instantly
- 🛒 **Shopping Cart** - Add/remove items
- 💳 **Checkout** - Multiple payment methods
- 📦 **Shipping** - Multiple shipping options
- 📋 **Order History** - View past orders
- ⭐ **Reviews** - Rate and review books
- 🤖 **Recommendations** - AI-powered suggestions
- 👤 **Profile** - Manage your account

---

## 🎯 Next Steps

### For Users
1. Register an account
2. Browse books
3. Place an order
4. Write reviews
5. Get recommendations

### For Developers
1. Read ARCHITECTURE.md
2. Check API_DOCUMENTATION.md
3. Explore the code (`frontend/app.py`)
4. Try modifying CSS in `frontend/static/css/style.css`
5. Look at Flask routes in `frontend/app.py`

### For Ops/DevOps
1. Check docker-compose.yml
2. Look at Dockerfiles
3. Test service communication
4. Monitor logs
5. Try scaling (advanced)

---

## 📞 Quick Commands Cheat Sheet

```bash
# Start everything
docker-compose up -d

# Stop everything
docker-compose down

# View all containers
docker-compose ps

# View logs
docker-compose logs -f

# Rebuild images
docker-compose build --no-cache

# View logs for specific service
docker-compose logs -f frontend

# Execute command in container
docker-compose exec frontend python app.py

# Remove everything (including data!)
docker-compose down -v

# Restart all services
docker-compose restart

# Run single service
docker-compose up frontend
```

---

## ✅ You're Ready!

Everything is set up and ready. Now:

1. ✅ Docker is running
2. ✅ Services are started
3. ✅ Frontend is available
4. ✅ You can shop!

**Open http://localhost:3000 now! 🚀**

---

## 🆘 Still Need Help?

### Check These Docs
- **Having trouble starting?** → See Troubleshooting above
- **Want to understand the system?** → Read ARCHITECTURE.md
- **Need API details?** → Check API_DOCUMENTATION.md
- **Want to test features?** → Follow TESTING_GUIDE.md
- **Need frontend help?** → See FRONTEND_README.md

### Docker Issues?
- Install latest Docker Desktop from docker.com
- Make sure Docker daemon is running
- Check available disk space

### Still Stuck?
1. Check `docker-compose logs` for errors
2. Make sure all ports (3000, 8000-8011) are available
3. Try `docker-compose down && docker-compose up -d` to reset

---

## 🎉 Summary

**You now have:**
- ✅ 12 backend microservices
- ✅ 1 modern web frontend
- ✅ Docker containerization
- ✅ Complete documentation
- ✅ Full e-commerce platform

**All ready to use in one command:**
```bash
docker-compose up -d
```

**Let's go! 🚀**

Open http://localhost:3000 →
