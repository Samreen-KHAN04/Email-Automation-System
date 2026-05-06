from dotenv import load_dotenv
import os

load_dotenv()

print(f"Email: {os.getenv('EMAIL_ADDRESS')}")
print(f"DRY_RUN: {os.getenv('DRY_RUN')}")
print(f"SMTP Server: {os.getenv('SMTP_SERVER')}")
