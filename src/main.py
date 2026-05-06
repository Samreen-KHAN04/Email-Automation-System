from src.email_engine import EmailEngine

if __name__ == "__main__":
    print("="*50)
    print("EMAIL AUTOMATION SYSTEM")
    print("="*50)
    
    engine = EmailEngine()
    engine.send_test_email()
    
    print("\nTo start the UI, run: streamlit run ui/app.py")
