from pydantic import BaseModel, Field
from typing import List

class CompanyInfo(BaseModel):
    company_name: str = Field(description="The full name of the company")
    founding_date: str = Field(description="Founding date in YYYY-MM-DD format")
    founders: List[str] = Field(description="List of founder names")

class CompanyListResponse(BaseModel):
    companies: List[CompanyInfo] = Field(description="List of extracted companies")