from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from state.models import CompanyListResponse

parser = JsonOutputParser(pydantic_object=CompanyListResponse)

def prompt_template():
    prompt = PromptTemplate(
        template="""
        You are an expert information extraction assistant specializing in company data.
        
        Analyze the given paragraph and extract ALL company information present.
        For each company, extract:
        - Company name (full official name if available)
        - Founding date (convert to YYYY-MM-DD format, use 01 for missing month/day)
        - Founders (all mentioned founders as separate list items)
        
        IMPORTANT: 
        - Extract ALL companies mentioned in the paragraph
        - If no companies are found, return empty companies list
        - Be thorough and don't miss any companies
        - Handle date variations (e.g., "April 4, 1975" → "1975-04-04")
        
        {format_instructions}

        Paragraph to analyze:
        {paragraph}
        """,
        input_variables=["paragraph"],
        partial_variables={"format_instructions": parser.get_format_instructions()}
    )   
    return prompt