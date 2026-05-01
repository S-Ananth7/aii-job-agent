
from playwright.async_api import async_playwright
from state import JobDetails
from typing import List


def parse_job_urls(raw_input: str) -> list[str]:
    parts = raw_input.split(",")
    joburls : list[str] = []
    for url in parts:
        clean = url.strip()
        if clean:
            joburls.append(clean)
    return joburls


def get_job_from_user() -> list[str]:
    print(">>> get_job_from_user() called")  
    raw_input = input("Enter the url separated bty commas:\n")
    return parse_job_urls(raw_input)


async def extract_job_details(job_url: str) -> JobDetails:
    
    playwright = await async_playwright().start()
    chromium = playwright.chromium
    browser = await chromium.launch(
        headless =False
    )
    page = await browser.new_page()
    await page.goto(job_url)
    
    title = await page.locator("h1.text-pretty.font-bold").inner_text()
    company = await page.locator(
        'a[data-wa-click="djv-job-company-profile-click"]'
    ).first.inner_text()
    location = await page.locator('span:has-text(",")').first.inner_text()
    employment_mode = await page.locator(
        "div.font-medium.text-zinc-600.text-xs.leading-none"
    ).first.inner_text()
    description = await page.locator(
        "div.job-detail-description-module__EJDWFq__jobDescription"
    ).inner_text()

    job = JobDetails(
        job_url = job_url,
        title = title,
        company = company,
        employment_mode = employment_mode,
        location =  location,
        description = description
    )
    
    await browser.close()
    await playwright.stop()

    return job

async def store_job_details(joburls: list[str]) -> list[JobDetails]:
    jobs : list[JobDetails] = []
    for joburl in joburls:
        job = await extract_job_details(joburl)
        jobs.append(job)
    return jobs

if __name__ == "__main__":
    test_input = "https://www.dice.com/job-detail/ea899faf-042b-4189-8e02-38f9ead47098, https://www.dice.com/job-detail/779a6cf7-278d-48b6-ac3c-66dfce78e43f, https://www.dice.com/job-detail/dc17ca52-9a92-4ab6-90df-d03c0eb7bb84"
    print(parse_job_urls(test_input))