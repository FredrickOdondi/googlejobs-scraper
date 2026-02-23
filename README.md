# Google Jobs Scraper

A web-based job scraping application built with FastAPI (Python) that searches for jobs and displays results in a beautiful, responsive interface with CSV export functionality.

## Features

- **Job Search**: Search for jobs by title/keywords and location
- **Beautiful UI**: Modern, responsive interface built with Bootstrap 5
- **Real-time Results**: Instant job listings with company info, salary, and more
- **CSV Export**: Export search results to CSV file for analysis
- **Configurable Results**: Choose how many results to display (5, 10, 20, or 50)

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd googlejobs-scraper
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Start the server:**
   ```bash
   python main.py
   ```

   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Open your browser:**
   Navigate to `http://localhost:8000`

3. **Search for jobs:**
   - Enter a job title or keywords (e.g., "Software Engineer", "Data Analyst")
   - Optionally enter a location (e.g., "San Francisco, CA")
   - Select the number of results you want
   - Click "Search Jobs"

4. **Export results:**
   - After searching, click "Export CSV" to download the results

## API Endpoints

### Web Interface
- `GET /` - Home page with search interface

### API Endpoints
- `POST /api/scrape` - Scrape jobs based on query
  - Parameters: `query` (required), `location` (optional), `num_results` (optional)
  - Returns JSON with job listings

- `GET /api/export/csv` - Export jobs as CSV
  - Parameters: `query` (required), `location` (optional), `num_results` (optional)
  - Returns CSV file download

- `GET /health` - Health check endpoint

## Project Structure

```
googlejobs-scraper/
├── main.py              # FastAPI application and scraper logic
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html      # Frontend interface
├── static/
│   ├── css/           # Custom CSS (optional)
│   └── js/            # Custom JavaScript (optional)
└── README.md          # This file
```

## Technologies Used

- **Backend**: FastAPI, Python 3.8+
- **Frontend**: HTML5, Bootstrap 5, JavaScript
- **HTTP Client**: HTTPX for async requests
- **Data Processing**: Pandas for CSV export
- **Web Scraping**: BeautifulSoup4, lxml

## Notes

- This scraper uses mock data for demonstration purposes due to Google's anti-scraping measures
- For production use, consider using official APIs like:
  - Google Cloud Talent Solution
  - SerpAPI
  - Indeed API
  - LinkedIn API

## Customization

You can easily customize the scraper by:

1. **Adding more job sources**: Modify the `GoogleJobsScraper` class in `main.py`
2. **Changing the UI**: Edit `templates/index.html`
3. **Adding filters**: Extend the search form and backend logic
4. **Adding authentication**: Implement FastAPI security features

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to submit issues and enhancement requests!
# googlejobs-scraper
