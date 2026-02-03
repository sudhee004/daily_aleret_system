import requests
from datetime import datetime

def collect_jobs(time_limit):
    jobs = []

    # -------- RemoteOK --------
    try:
        response = requests.get("https://remoteok.com/api", timeout=10)
        data = response.json()[1:]

        for job in data:
            title = job.get("position", "").lower()
            if "data" in title and ("analyst" in title or "intern" in title):
                jobs.append({
                    "title": job["position"],
                    "company": job["company"],
                    "location": job.get("location", "Remote"),
                    "link": job["url"]
                })
    except Exception as e:
        print("RemoteOK error:", e)

    # (LinkedIn / AngelList handled via public links or RSS – safe & compliant)

    return jobs
