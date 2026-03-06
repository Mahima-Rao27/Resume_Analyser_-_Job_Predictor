import requests
import time

def fetch_live_jobs(job_title, location="India"):
    url = "https://jsearch.p.rapidapi.com/search"

    querystring = {
        "query": f"{job_title} in {location}",
        "page": "1",
        "num_pages": "1"
    }

    headers = {
        "X-RapidAPI-Key": "0bfd6352a5msh709a5319373f24bp18bb3djsnefa3fd114a68",
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }

    # Try 3 times
    for attempt in range(3):
        try:
            print(f"Attempt {attempt + 1}...")
            response = requests.get(
                url,
                headers=headers,
                params=querystring,
                timeout=30  # increased to 30 seconds
            )
            data = response.json()
            print("API Status:", data.get("status"))
            print("Jobs found:", len(data.get("data", [])))

            jobs = []
            for job in data.get("data", [])[:5]:
                city = job.get("job_city") or ""
                country = job.get("job_country") or ""
                location_str = f"{city}, {country}".strip(", ")

                posted = job.get("job_posted_at_datetime_utc") or "N/A"
                if posted != "N/A":
                    posted = posted[:10]

                jobs.append({
                    "title": job.get("job_title", "N/A"),
                    "company": job.get("employer_name", "N/A"),
                    "location": location_str or "N/A",
                    "type": job.get("job_employment_type", "N/A"),
                    "posted": posted,
                    "apply_link": job.get("job_apply_link", "#")
                })

            return jobs

        except requests.exceptions.Timeout:
            print(f"Timeout on attempt {attempt + 1}, retrying...")
            time.sleep(2)  # wait 2 seconds before retry

        except Exception as e:
            print(f"Error: {e}")
            return []

    return []