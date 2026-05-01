

from pydantic import BaseModel


class JobDetails(BaseModel): 
    job_url: str
    title: str
    company: str
    location: str
    employment_mode: str
    description: str

