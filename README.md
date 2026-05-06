# 📧 Email Automation & Reminder System

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🎯 Overview

An enterprise-ready email automation system that sends personalized, scheduled reminders using CSV data, SMTP, and a beautiful Streamlit dashboard.

## ✨ Features

- 🤖 **Automated Scheduling** - Send emails at exact dates/times
- 📊 **Beautiful Dashboard** - Monitor statistics in real-time
- 📝 **Data Management** - Edit contacts and reminders visually
- 📈 **Analytics & Reports** - Track success rates and download CSV reports
- 🔒 **Safe Testing** - DRY RUN mode prevents accidental emails
- 🎨 **HTML Templates** - Professional, customizable email designs

## 🛠️ Tech Stack

- **Backend**: Python, smtplib, schedule
- **Frontend**: Streamlit, Plotly
- **Data**: Pandas, CSV
- **Email**: SMTP (Gmail compatible)

## 🚀 Quick Start

### 1. Clone the repository
\\\ash
git clone https://github.com/yourusername/Email-Automation-Reminder-System.git
cd Email-Automation-Reminder-System
\\\

### 2. Install dependencies
\\\ash
pip install -r requirements.txt
\\\

### 3. Configure email settings
Edit \.env\ file with your Gmail credentials:
\\\env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_16_character_app_password
DRY_RUN=True
\\\

### 4. Run the application
\\\ash
# Terminal 1: Run the UI
streamlit run ui/app.py

# Terminal 2: Run the scheduler (optional)
python src/main.py
\\\

## 📁 Project Structure

\\\
Email-Automation-Reminder-System/
├── src/
│   ├── email_engine.py    # Core email logic
│   └── main.py            # Scheduler
├── ui/
│   └── app.py             # Streamlit dashboard
├── data/
│   ├── contacts.csv       # Contact list
│   └── reminders.csv      # Reminder schedule
├── templates/
│   └── email_template.html
├── outputs/               # Email reports
├── logs/                  # System logs
└── .env                   # Configuration
\\\

## 🎬 Usage Examples

### Adding a Reminder
1. Open the Streamlit UI
2. Go to "Manage Data" tab
3. Add a new row with contact name, date, and time
4. Save and the scheduler will handle the rest

### Sending Test Emails
1. Set \DRY_RUN=True\ in .env
2. Run the UI and click "Send Emails"
3. Check logs to verify everything works
4. Set \DRY_RUN=False\ for live emails

## 📊 Sample Output

\\\
🚀 EMAIL AUTOMATION SCHEDULER STARTED
📧 Mode: DRY RUN (No emails)
⏰ Checking for reminders every minute...

✅ Loaded 5 contacts
✅ Loaded 5 reminders
📧 DRY RUN: Would send to alice@example.com
📊 Report generated at outputs/email_report.csv
\\\

## 🔐 Security Best Practices

- ✅ Never commit \.env\ file
- ✅ Use Gmail App Passwords, not real passwords
- ✅ Test with \DRY_RUN=True\ first
- ✅ Keep logs and reports in \.gitignore\

## 🎓 Learning Outcomes

- SMTP protocol and email automation
- CSV data manipulation with Pandas
- Task scheduling with Python
- Building interactive dashboards with Streamlit
- Production-ready project structure

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

## 📝 License

MIT License - feel free to use for learning and production!

## 🙏 Acknowledgments

- Built for Python course project
- Inspired by enterprise automation needs
- Special thanks to the open-source community

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---
⭐ Star this repository if you find it useful!
