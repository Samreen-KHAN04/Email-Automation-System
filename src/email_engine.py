import os
import smtplib
import pandas as pd
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

class EmailEngine:
    def __init__(self):
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", 587))
        self.email_address = os.getenv("EMAIL_ADDRESS")
        self.email_password = os.getenv("EMAIL_PASSWORD")
        self.dry_run = os.getenv("DRY_RUN", "True").lower() == "true"
        self.base_dir = Path(__file__).parent.parent
        
    def send_test_email(self):
        """Simple test function to verify email setup"""
        print("="*50)
        print("Email Engine Test")
        print("="*50)
        print(f"Mode: {'DRY RUN' if self.dry_run else 'LIVE'}")
        print(f"Email: {self.email_address}")
        print(f"SMTP Server: {self.smtp_server}")
        
        if self.dry_run:
            print("✓ DRY RUN: No email actually sent")
            print("  This is just a test. Set DRY_RUN=False in .env to send real emails.")
            return True
        else:
            try:
                msg = MIMEMultipart()
                msg['From'] = self.email_address
                msg['To'] = self.email_address
                msg['Subject'] = "Test Email from Automation System"
                
                body = """Hello!
                
This is a test email from your Email Automation System.

If you received this, your configuration is working correctly!

Best regards,
Automation System"""
                
                msg.attach(MIMEText(body, 'plain'))
                
                with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                    server.starttls()
                    server.login(self.email_address, self.email_password)
                    server.send_message(msg)
                
                print("✓ Email sent successfully!")
                return True
                
            except Exception as e:
                print(f"✗ Error: {e}")
                return False
    
    def load_contacts(self):
        """Load contacts from CSV file"""
        try:
            contacts_path = self.base_dir / "data" / "contacts.csv"
            if contacts_path.exists():
                df = pd.read_csv(contacts_path)
                return df.to_dict('records')
            else:
                print(f"Contacts file not found: {contacts_path}")
                return []
        except Exception as e:
            print(f"Error loading contacts: {e}")
            return []
    
    def load_reminders(self):
        """Load reminders from CSV file"""
        try:
            reminders_path = self.base_dir / "data" / "reminders.csv"
            if reminders_path.exists():
                df = pd.read_csv(reminders_path)
                return df.to_dict('records')
            else:
                print(f"Reminders file not found: {reminders_path}")
                return []
        except Exception as e:
            print(f"Error loading reminders: {e}")
            return []
    
    def get_statistics(self):
        """Get system statistics"""
        contacts = self.load_contacts()
        reminders = self.load_reminders()
        
        return {
            'total_contacts': len(contacts),
            'total_reminders': len(reminders),
            'dry_run_mode': self.dry_run,
            'email_configured': bool(self.email_address and self.email_password)
        }