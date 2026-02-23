from fastapi import FastAPI, HTTPException, Form
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
import httpx
import pandas as pd
import io
from typing import List
from datetime import datetime

app = FastAPI(title="Google Jobs Scraper")

templates = Jinja2Templates(directory="templates")

# SerpAPI configuration
SERPAPI_KEY = "31baa192d94faa0fef6a1b05b0d4788e197e9b5d050a8b306596218f09270aa1"


class GoogleJobsScraper:
    """Google Jobs scraper using SerpAPI."""

    def __init__(self):
        self.api_key = SERPAPI_KEY
        self.base_url = "https://serpapi.com/search"

    async def search_jobs(self, query: str, location: str = "", num_results: int = 10) -> List[dict]:
        """Scrape Google Jobs using SerpAPI."""
        jobs = []

        try:
            params = {
                "engine": "google_jobs",
                "q": query,
                "api_key": self.api_key,
                "hl": "en",
                "gl": "us",
                "num": num_results,  # Request specific number of results
            }

            if location:
                params["location"] = location

            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(self.base_url, params=params)
                response.raise_for_status()

                data = response.json()

                # Extract jobs from the response
                jobs_results = data.get("jobs_results", [])

                for job in jobs_results:
                    try:
                        # Extract job details
                        title = job.get("title", "N/A")
                        company_name = job.get("company_name", "N/A")
                        location = job.get("location", "N/A")

                        # Get company website/domain
                        company_domain = "N/A"
                        # Try to get company website from various fields
                        if "company_website" in job and job["company_website"]:
                            company_website = job["company_website"]
                            if company_website and "http" in company_website:
                                from urllib.parse import urlparse
                                parsed = urlparse(company_website)
                                company_domain = parsed.netloc.replace("www.", "")

                        # If no company website, try to derive from company name
                        if company_domain == "N/A" and company_name != "N/A":
                            # Create a simple domain from company name
                            company_clean = company_name.lower()
                            # Remove common suffixes and special characters
                            company_clean = company_clean.replace(", inc.", "").replace(", inc", "").replace(" inc.", "").replace(" inc", "")
                            company_clean = company_clean.replace(", llc", "").replace(" llc", "").replace(" llc.", "")
                            company_clean = company_clean.replace(" corporation", "").replace(" corp.", "").replace(" corp", "")
                            company_clean = company_clean.replace(" ltd.", "").replace(" ltd", "")
                            company_clean = company_clean.replace(",", "").replace(".", "")
                            company_clean = company_clean.replace(" ", "").replace("&", "").replace("-", "")
                            company_clean = company_clean.replace("'", "")

                            if company_clean:
                                company_domain = f"{company_clean}.com"

                        # Get description
                        description = job.get("description", "N/A")
                        if description and len(description) > 500:
                            description = description[:500] + "..."

                        # Get job URL - try to get the actual application link
                        job_url = "N/A"
                        if "apply_options" in job and job["apply_options"]:
                            # Get the first application link (usually the company's direct link)
                            for option in job["apply_options"]:
                                if "link" in option and option["link"]:
                                    job_url = option["link"]
                                    break

                        # Fallback to share_link if no apply_options found
                        if job_url == "N/A" and "share_link" in job:
                            job_url = job["share_link"]

                        # Final fallback to Google Jobs URL
                        if job_url == "N/A" and job.get("job_id"):
                            job_url = f"https://www.google.com/search?q=jobs+jid+{job.get('job_id', '')}"

                        # Get detected extensions (salary, date posted, etc.)
                        extensions = job.get("detected_extensions", {})

                        # Format salary
                        salary = "N/A"
                        if "salary" in extensions:
                            salary_data = extensions["salary"]
                            if isinstance(salary_data, dict):
                                currency = salary_data.get("currency", "USD")
                                min_val = salary_data.get("min", "")
                                max_val = salary_data.get("max", "")
                                unit = salary_data.get("unit", "year")

                                if min_val and max_val:
                                    salary = f"{currency} {min_val:,} - {max_val:,} / {unit}"
                                elif min_val:
                                    salary = f"{currency} {min_val:,} / {unit}"
                            else:
                                salary = str(salary_data)

                        # Get posted date
                        posted_at = extensions.get("posted_at", "N/A")

                        # Get schedule type (employment type)
                        schedule_type = extensions.get("schedule_type", "N/A")

                        job_item = {
                            "title": title,
                            "company": company_name,
                            "company_domain": company_domain,
                            "location": location,
                            "description": description,
                            "url": job_url,
                            "date_posted": posted_at,
                            "employment_type": schedule_type,
                            "salary": salary
                        }

                        jobs.append(job_item)

                    except Exception as e:
                        print(f"Error parsing job: {e}")
                        continue

                print(f"Successfully extracted {len(jobs)} jobs from SerpAPI")

        except httpx.HTTPStatusError as e:
            error_detail = e.response.json() if e.response.headers.get("content-type", "").startswith("application/json") else e.response.text
            raise HTTPException(
                status_code=e.response.status_code,
                detail=f"SerpAPI error: {error_detail}"
            )
        except Exception as e:
            print(f"Error during scraping: {str(e)}")
            raise HTTPException(
                status_code=500,
                detail=f"Error scraping Google Jobs: {str(e)}"
            )

        return jobs[:num_results]


scraper = GoogleJobsScraper()


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render the home page."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/scrape")
async def scrape_jobs(query: str = Form(...), location: str = Form(""), num_results: int = Form(10)):
    """Scrape jobs based on query and location."""
    if not query:
        raise HTTPException(status_code=400, detail="Query parameter is required")

    jobs = await scraper.search_jobs(query, location, num_results)

    return {
        "success": True,
        "query": query,
        "location": location,
        "count": len(jobs),
        "jobs": jobs
    }


@app.get("/api/export/csv")
async def export_csv(query: str, location: str = "", num_results: int = 10):
    """Export scraped jobs as CSV file."""
    jobs = await scraper.search_jobs(query, location, num_results)

    if not jobs:
        raise HTTPException(status_code=404, detail="No jobs found to export")

    df = pd.DataFrame(jobs)
    output = io.StringIO()
    df.to_csv(output, index=False)

    filename = f"google_jobs_{query.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    return StreamingResponse(
        io.BytesIO(output.getvalue().encode('utf-8')),
        media_type='text/csv',
        headers={
            'Content-Disposition': f'attachment; filename="{filename}"'
        }
    )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
