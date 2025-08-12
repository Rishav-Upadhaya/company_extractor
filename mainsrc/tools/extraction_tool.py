from langchain.tools import tool
from typing import List
from state.models import CompanyInfo
from agents.company_agent import runnable_chain

@tool
def extract_companies_from_paragraph(paragraph: str) -> List[CompanyInfo]:
    """
    Extract company information from a given paragraph using AI parsing.
    
    Args:
        paragraph (str): The text paragraph to analyze
        
    Returns:
        List[CompanyInfo]: List of extracted company information
    """
    chain = runnable_chain()
    
    try:
        result = chain.invoke({"paragraph": paragraph})
        
        # Handle the structured response
        if hasattr(result, 'companies'):
            return result.companies
        elif isinstance(result, dict) and 'companies' in result:
            return [CompanyInfo(**company) for company in result['companies']]
        else:
            print(f"⚠️ Unexpected result structure: {type(result)}")
            return []
            
    except Exception as e:
        print(f"⚠️ Extraction failed for paragraph: {str(e)[:100]}...")
        return []