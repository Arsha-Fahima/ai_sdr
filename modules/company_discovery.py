import google.generativeai as genai
import pandas as pd
import re
from config import GEMINI_API_KEY, GEMINI_MODEL

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(GEMINI_MODEL)


def discover_companies(your_company, product, icp, count=10):
    """
    Uses Gemini to find relevant target companies
    """
    prompt = f"""
    You are a B2B market research agent.

    My company: {your_company}
    Product: {product}
    Ideal customer profile: {icp}

    Target customer rules:
- Small to mid-sized B2B companies (10–500 employees)
- NOT banks, NOT pharma, NOT retail giants, NOT logistics giants
- Prefer SaaS, manufacturing vendors, system integrators, IT services

    Task:
    - Find {count} relevant B2B companies that would benefit from this product
    - Return company name and website domain only
    - Output as plain text list:
      Company Name | domain.com
    """

    response = model.generate_content(prompt)
    text = response.text

    companies = []
    for line in text.split("\n"):
        match = re.search(r"(.+)\s\|\s([\w.-]+\.\w+)", line)
        if match:
            companies.append({
                "Company": match.group(1).strip(),
                "Domain": match.group(2).strip()
            })

    df = pd.DataFrame(companies)
    df.to_csv("data/companies.csv", index=False)
    return df
