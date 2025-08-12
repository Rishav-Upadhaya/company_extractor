from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate
from llm.gemini import get_gemini
from utils.systemprompt import parser, prompt_template
from tools.extraction_tool import extract_companies_from_paragraph
from tools.csv_tool import save_companies_to_csv
from pathlib import Path
from typing import List
from state.models import CompanyInfo
import time

def runnable_chain():
    """Create the LCEL runnable chain for company extraction."""
    prompt = prompt_template()
    llm = get_gemini()
    chain = prompt | llm | parser
    return chain

def extract_with_rate_limiting(paragraph: str, delay: float = 1.0) -> List[CompanyInfo]:
    """Extract companies with rate limiting to avoid API quota issues."""
    try:
        time.sleep(delay)  # Add delay between requests
        chain = runnable_chain()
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

def process_essay_simple(essay_path: str = "database/data.txt") -> str:
    """
    Simplified processing without agent - direct extraction and CSV save.
    
    Args:
        essay_path (str): Path to the essay file
        
    Returns:
        str: Result message
    """
    try:
        # Read the essay
        essay_text = Path(essay_path).read_text(encoding="utf-8")
        paragraphs = [p.strip() for p in essay_text.split("\n\n") if p.strip()]
        
        print(f"📖 Processing {len(paragraphs)} paragraphs...")
        
        # Extract companies from all paragraphs
        all_companies = []
        for i, paragraph in enumerate(paragraphs, 1):
            print(f"\n🔍 Processing paragraph {i}/{len(paragraphs)}...")
            
            # Skip paragraphs that are too short or don't contain company info
            if len(paragraph) < 100 or "founded" not in paragraph.lower():
                print(f"⏭️ Skipping paragraph {i} - no company info detected")
                continue
            
            # Extract with rate limiting
            companies = extract_with_rate_limiting(paragraph, delay=2.0)
            
            if companies:
                print(f"✅ Found {len(companies)} companies in paragraph {i}")
                all_companies.extend(companies)
            else:
                print(f"⚠️ No companies extracted from paragraph {i}")
        
        # Save all companies to CSV
        if all_companies:
            # Convert to dict format for CSV tool
            companies_dict = [company.dict() for company in all_companies]
            
            # Save directly without tool validation issues
            save_result = save_companies_directly(all_companies)
            print(f"\n📊 Final Result: {save_result}")
            return save_result
        else:
            return "❌ No companies were extracted from the essay"
            
    except FileNotFoundError:
        return f"❌ Essay file not found: {essay_path}"
    except Exception as e:
        return f"❌ Processing failed: {str(e)}"

def save_companies_directly(companies: List[CompanyInfo], output_path: str = "company_info.csv") -> str:
    """Direct CSV save without tool wrapper."""
    try:
        import csv
        
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            # Write header matching expected format
            writer.writerow(["S.N.", "Company Name", "Founded in", "Founded by"])
            
            for idx, company in enumerate(companies, 1):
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
        
        return f"✅ Successfully saved {len(companies)} companies to {output_path}"
    
    except Exception as e:
        return f"❌ Failed to save CSV: {str(e)}"

def company_agent():
    """Main entry point for the company extraction system."""
    return process_essay_simple()