# Quick Start Guide

## Option 1: Using the startup script (Recommended)

### macOS/Linux:
```bash
./run.sh
```

### Windows:
```bash
run.bat
```

## Option 2: Manual setup

### 1. Create and activate virtual environment
```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python main.py
```

## Access the Application

Once the server is running, open your browser and go to:
```
http://localhost:8000
```

## Example Searches

Try these searches:
- "Software Engineer" in "San Francisco, CA"
- "Data Analyst" in "New York, NY"
- "Product Manager"
- "Frontend Developer" in "Remote"

## Features

✅ Search jobs by title and location
✅ View results in a beautiful table
✅ Export results to CSV
✅ Choose number of results (5-50)
✅ Responsive design (works on mobile)

## Troubleshooting

**Port already in use?**
Change the port in `main.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8001)  # Change to 8001 or any available port
```

**Dependencies not installing?**
Try upgrading pip:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Notes

- The scraper currently returns mock data for demonstration
- For production use, integrate with job APIs like SerpAPI or Google Cloud Talent Solution
- The application runs on port 8000 by default
