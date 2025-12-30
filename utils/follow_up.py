import schedule
import time
import pandas as pd
from modules.email_generator import generate_email
from modules.email_sender import send_email

def follow_up():
    leads = pd.read_csv("data/leads.csv")
    for _, row in leads.iterrows():
        if row.get("Followed_Up") != True:
            body = generate_email(row['Name'], row['Company'], row['Role'])
            send_email(row['Email'], body)
            leads.at[_, 'Followed_Up'] = True
    leads.to_csv("data/leads.csv", index=False)

# Schedule daily follow-up at 10:00
schedule.every().day.at("10:00").do(follow_up)

while True:
    schedule.run_pending()
    time.sleep(60)
