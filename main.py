from datetime import datetime, timedelta
from job_scraper import collect_jobs
from mailer import send_email

def main():
    print("🔍 Starting daily job search...")

    # Time window: last 12 hours
    time_limit = datetime.utcnow() - timedelta(hours=12)

    jobs = collect_jobs(time_limit)

    if not jobs:
        print("❌ No new jobs found.")
        return

    print(f"✅ {len(jobs)} jobs found. Sending email...")
    send_email(jobs)

    print("📧 Email sent successfully!")


if __name__ == "__main__":
    main()
