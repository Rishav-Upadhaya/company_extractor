from langchain.tools import tool
import csv
from typing import List
from state.models import CompanyInfo

@tool
def save_companies_to_csv(companies: List[dict], output_path: str = "company_info.csv") -> str:
    """
    Save extracted company information to a CSV file.
    
    Args:
        companies (List[dict]): List of company dictionaries to save
        output_path (str): Path where to save the CSV file
        
    Returns:
        str: Success message with file path
    """
    try:
        # Convert dicts to CompanyInfo objects if needed
        company_objects = []
        for company in companies:
            if isinstance(company, dict):
                company_objects.append(CompanyInfo(**company))
            elif isinstance(company, CompanyInfo):
                company_objects.append(company)
        
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            # Write header matching expected format
            writer.writerow(["S.N.", "Company Name", "Founded in", "Founded by"])
            
            for idx, company in enumerate(company_objects, 1):
                # Handle empty founders list safely
                if not company.founders or len(company.founders) == 0:
                    founders_str = "[]"
                elif len(company.founders) == 1:
                    founders_str = f"['{company.founders[0]}']"
                else:
                    founders_str = str(company.founders)
                
                writer.writerow([
                    idx,
                    company.company_name,
                    company.founding_date,
                    founders_str
                ])
        
        return f"✅ Successfully saved {len(company_objects)} companies to {output_path}"
    
    except Exception as e:
        return f"❌ Failed to save CSV: {str(e)}"