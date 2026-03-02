# Terminal Commands - Fashion AR Assistant

## 🚀 Copy & Paste Commands

### Windows (PowerShell)

#### First Time Setup:
```bash
cd d:\Downloads\Sambu_1
.venv\Scripts\activate
pip install -r requirements.txt
cd backend
python app.py
```

#### Every Time After (Just 4 lines):
```bash
cd d:\Downloads\Sambu_1
.venv\Scripts\activate
cd backend
python app.py
```

#### Then Open Browser:
```
http://localhost:5000
```

---

## Mac/Linux

#### First Time Setup:
```bash
cd ~/Downloads/Sambu_1
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd backend
python app.py
```

#### Every Time After:
```bash
cd ~/Downloads/Sambu_1
source .venv/bin/activate
cd backend
python app.py
```

#### Then Open Browser:
```
http://localhost:5000
```

---

## 📋 What Each Command Does

| Command | Purpose |
|---------|---------|
| `cd d:\Downloads\Sambu_1` | Go to project folder |
| `.venv\Scripts\activate` | Activate virtual environment (Windows) |
| `source .venv/bin/activate` | Activate virtual environment (Mac/Linux) |
| `pip install -r requirements.txt` | Install all Python packages |
| `cd backend` | Go to backend folder |
| `python app.py` | Start the application server |

---

## ✅ When It's Working

You should see:
```
WARNING: This is a development server. Do not use it in production deployment.
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

---

## 🔗 Access Points

- **Website**: http://localhost:5000
- **API**: http://localhost:5000/api
- **Health Check**: http://localhost:5000/api/health

---

## ⚠️ Keep Terminal Running!

**Don't close this terminal while using the website!** The terminal must stay open and running for the website to work.

---

## 🆘 Quick Fixes

### "Port already in use"
```bash
# Change port in backend/app.py line ~500
# Change: app.run(port=5000)
# To: app.run(port=8000)
```

### "ModuleNotFoundError"
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### "Website won't load"
1. Check terminal shows "Running on http://127.0.0.1:5000" ✓
2. Press Ctrl+F5 in browser to hard refresh
3. Clear browser cache

---

**Version**: 1.0  
**Last Updated**: March 2024
