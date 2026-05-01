import asyncio
import csv
from tools import get_job_from_user, store_job_details


async def main():
    joburls = get_job_from_user()
    jobs = await store_job_details(joburls)
    print("Job URLs from user:", joburls) 
    
    with open('jobs.csv', 'w', newline = '') as csvfile:
        fieldnames= ['job_url', 'title', 'company', 'location', 'employment_mode','description']
        writer = csv.DictWriter(csvfile, fieldnames = fieldnames )

        writer.writeheader()
        for job in jobs:
            writer.writerow({
                'job_url' : job.job_url,
                'title': job.title,
                'company': job.company,
                'location': job.location,
                'employment_mode': job.employment_mode,
                'description': job.description
            })

if __name__ == "__main__":
    asyncio.run(main())