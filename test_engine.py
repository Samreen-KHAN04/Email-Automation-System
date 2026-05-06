from src.email_engine import EmailEngine
import sys

print("Testing Email Engine...")
print("-" * 40)

try:
    e = EmailEngine()
    print("✓ EmailEngine initialized successfully")
    print(f"  Mode: {'DRY RUN' if e.dry_run else 'LIVE'}")
    print(f"  Email: {e.email_address}")
    print(f"  SMTP: {e.smtp_server}:{e.smtp_port}")
    
    # Test sending
    result = e.send_test_email()
    
    if result:
        print("\n✓ Test completed successfully!")
    else:
        print("\n✗ Test failed. Check your .env file.")
        
except Exception as ex:
    print(f"✗ Error: {ex}")
    print("\nPossible fixes:")
    print("1. Check if .env file exists")
    print("2. Verify EMAIL_ADDRESS in .env")
    print("3. Run: pip install python-dotenv pandas")
