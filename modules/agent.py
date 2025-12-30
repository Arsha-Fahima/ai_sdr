import pandas as pd
from modules.company_discovery import discover_companies
from modules.snov_client import fetch_leads_from_domain
from modules.email_generator import generate_email
from modules.email_sender import send_email


def run_sdr_agent(
    your_company,
    product,
    icp,
    companies_count=5,
    leads_per_company=5,
    send=False
):
    # Step 1: Discover companies
    companies_df = discover_companies(
        your_company, product, icp, companies_count
    )

    all_leads = []

    # Step 2: Fetch leads from each company
    for _, row in companies_df.iterrows():
        domain = row["Domain"]
        try:
            leads_df = fetch_leads_from_domain(domain, leads_per_company)
            all_leads.append(leads_df)
        except Exception as e:
            print(f"Skipping {domain}: {e}")

    if not all_leads:
        return None

    # Combine leads
    leads_df = pd.concat(all_leads, ignore_index=True)

# 🚨 GUARD: No leads found
    if leads_df.empty or leads_df.columns.empty:
        return None

# Generate emails only if leads exist
    leads_df["Email_Content"] = leads_df.apply(
        lambda row: generate_email(
            row["Name"], row["Company"], row["Role"]
     ),
        axis=1
    )


    leads_df.to_csv("data/leads_with_emails.csv", index=False)

    # Step 4: Send emails (optional)
    if send:
        for _, row in leads_df.iterrows():
            send_email(row["Email"], row["Email_Content"])

    return leads_df
