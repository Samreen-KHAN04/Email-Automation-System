import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from src.email_engine import EmailEngine

# Page configuration
st.set_page_config(
    page_title="Email Automation System",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Dark Blue Theme CSS
st.markdown("""
<style>
    /* Main background colors */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #0f1535 50%, #131b44 100%);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #070b1f 0%, #0a0e27 100%);
        border-right: 1px solid #1e2a6e;
    }
    
    [data-testid="stSidebar"] * {
        color: #e0e7ff !important;
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #60a5fa !important;
        font-weight: 600 !important;
    }
    
    /* Main text */
    .stMarkdown, p, label, .stText, .stCaption {
        color: #c7d2fe !important;
    }
    
    /* Metric cards */
    [data-testid="stMetricValue"] {
        color: #3b82f6 !important;
        font-size: 2rem !important;
        font-weight: bold !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #93c5fd !important;
        font-size: 0.9rem !important;
    }
    
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #0f1535 0%, #131b44 100%);
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #1e2a6e;
        box-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        color: white !important;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }
    
    /* Data frames */
    .stDataFrame, .stDataEditor {
        background-color: #0f1535 !important;
        border-radius: 10px;
        border: 1px solid #1e2a6e;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #0a0e27;
        border-radius: 10px;
        padding: 5px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #131b44;
        border-radius: 8px;
        color: #93c5fd;
        padding: 8px 20px;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        color: white !important;
    }
    
    /* Alert boxes */
    .stAlert {
        background-color: #131b44 !important;
        border-left-color: #3b82f6 !important;
        color: #c7d2fe !important;
    }
    
    /* Input fields */
    .stTextInput > div > div > input, .stTextArea > div > textarea {
        background-color: #0a0e27 !important;
        color: #e0e7ff !important;
        border: 1px solid #1e2a6e !important;
        border-radius: 8px;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #0a0e27;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #1e3a8a;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #3b82f6;
    }
    
    hr {
        border-color: #1e2a6e !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'engine' not in st.session_state:
    st.session_state.engine = EmailEngine()

# Dark theme configuration for plots
PLOT_LAYOUT = dict(
    paper_bgcolor='rgba(15, 21, 53, 0.95)',
    plot_bgcolor='rgba(15, 21, 53, 0.95)',
    font=dict(color='#c7d2fe', size=12),
    title_font=dict(color='#60a5fa', size=16),
    xaxis=dict(
        gridcolor='#1e2a6e',
        linecolor='#1e2a6e',
        tickfont=dict(color='#93c5fd')
    ),
    yaxis=dict(
        gridcolor='#1e2a6e',
        linecolor='#1e2a6e',
        tickfont=dict(color='#93c5fd')
    ),
    legend=dict(
        font=dict(color='#c7d2fe'),
        bgcolor='rgba(15, 21, 53, 0.8)',
        bordercolor='#1e2a6e'
    )
)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <div style="font-size: 3rem;">📧</div>
        <h2 style="color: #3b82f6; margin-top: 10px;">Email Auto</h2>
        <div style="height: 2px; background: linear-gradient(90deg, #1e3a8a, #3b82f6, #1e3a8a); margin: 10px 0;"></div>
    </div>
    """, unsafe_allow_html=True)
    
    stats = st.session_state.engine.get_statistics() if hasattr(st.session_state.engine, 'get_statistics') else {
        'total_contacts': 0,
        'total_reminders': 0,
        'dry_run_mode': True,
        'email_configured': False
    }
    
    st.markdown("### ⚙️ System Status")
    
    if stats.get('dry_run_mode', True):
        st.warning("🔒 DRY RUN MODE")
        st.caption("No real emails will be sent")
    else:
        st.success("🔓 LIVE MODE")
        st.caption("Emails will be sent")
    
    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Contacts", stats.get('total_contacts', 0))
    with col2:
        st.metric("Reminders", stats.get('total_reminders', 0))
    
    st.markdown("---")
    st.markdown("### 📱 Navigation")
    
    page = st.radio("", [
        "🏠 Dashboard",
        "📝 Manage Data",
        "📧 Send Emails",
        "📈 Reports",
        "⚙️ Settings"
    ])

# Load data functions
@st.cache_data(ttl=10)
def load_contacts_data():
    try:
        df = pd.read_csv("data/contacts.csv")
        return df
    except:
        return pd.DataFrame()

@st.cache_data(ttl=10)
def load_reminders_data():
    try:
        df = pd.read_csv("data/reminders.csv")
        return df
    except:
        return pd.DataFrame()

# Main content
if page == "🏠 Dashboard":
    st.markdown("""
    <h1 style="text-align: center; background: linear-gradient(135deg, #3b82f6, #60a5fa); 
               -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
               background-clip: text; font-size: 2.5rem;">
        📊 Email Automation Dashboard
    </h1>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    contacts_df = load_contacts_data()
    reminders_df = load_reminders_data()
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Contacts", len(contacts_df), delta="Active")
    
    with col2:
        today = datetime.now().strftime("%Y-%m-%d")
        today_reminders = len(reminders_df[reminders_df['Reminder_Date'] == today]) if len(reminders_df) > 0 else 0
        st.metric("Today's Reminders", today_reminders, delta="Scheduled")
    
    with col3:
        high_priority = len(reminders_df[reminders_df['Priority'] == 'High']) if len(reminders_df) > 0 and 'Priority' in reminders_df.columns else 0
        st.metric("High Priority", high_priority, delta="Critical")
    
    with col4:
        st.metric("System Mode", "⚡ DRY RUN" if stats.get('dry_run_mode', True) else "🔴 LIVE")
    
    st.markdown("---")
    
    # Charts row
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Reminders by Priority")
        if len(reminders_df) > 0 and 'Priority' in reminders_df.columns:
            priority_counts = reminders_df['Priority'].value_counts()
            
            # Create bar chart
            fig = go.Figure(data=[
                go.Bar(
                    x=priority_counts.index,
                    y=priority_counts.values,
                    marker_color=['#ef4444', '#f59e0b', '#10b981'],
                    text=priority_counts.values,
                    textposition='auto',
                    textfont=dict(color='white', size=14)
                )
            ])
            
            fig.update_layout(
                **PLOT_LAYOUT,
                title="Priority Distribution",
                xaxis_title="Priority",
                yaxis_title="Count",
                showlegend=False,
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No priority data available")
    
    with col2:
        st.markdown("### 📅 Reminders by Day")
        if len(reminders_df) > 0:
            daily_counts = reminders_df['Reminder_Date'].value_counts().head(7)
            
            fig = go.Figure(data=[
                go.Scatter(
                    x=daily_counts.index,
                    y=daily_counts.values,
                    mode='lines+markers',
                    line=dict(color='#3b82f6', width=3),
                    marker=dict(size=10, color='#60a5fa', symbol='circle'),
                    fill='tozeroy',
                    fillcolor='rgba(59, 130, 246, 0.2)'
                )
            ])
            
            fig.update_layout(
                **PLOT_LAYOUT,
                title="Upcoming Reminders Trend",
                xaxis_title="Date",
                yaxis_title="Number of Reminders",
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No reminder data available")
    
    # Second row of charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Contacts by Department")
        if len(contacts_df) > 0 and 'Department' in contacts_df.columns:
            dept_counts = contacts_df['Department'].value_counts()
            
            fig = go.Figure(data=[
                go.Pie(
                    labels=dept_counts.index,
                    values=dept_counts.values,
                    hole=0.3,
                    marker=dict(colors=['#3b82f6', '#60a5fa', '#93c5fd', '#bfdbfe']),
                    textfont=dict(color='white', size=12),
                    insidetextorientation='radial'
                )
            ])
            
            fig.update_layout(
                **PLOT_LAYOUT,
                title="Department Distribution",
                height=400,
                showlegend=True
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No department data available")
    
    with col2:
        st.markdown("### ⏰ Completion Rate")
        if len(reminders_df) > 0:
            total_reminders = len(reminders_df)
            completed = len(reminders_df[reminders_df['Reminder_Date'] < datetime.now().strftime("%Y-%m-%d")]) if len(reminders_df) > 0 else 0
            completion_rate = (completed / total_reminders * 100) if total_reminders > 0 else 0
            
            fig = go.Figure(data=[
                go.Indicator(
                    mode="gauge+number+delta",
                    value=completion_rate,
                    title={'text': "Task Completion Rate", 'font': {'color': '#c7d2fe', 'size': 20}},
                    delta={'reference': 50, 'increasing.color': "#10b981", 'decreasing.color': "#ef4444"},
                    gauge={
                        'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#93c5fd"},
                        'bar': {'color': "#3b82f6"},
                        'bgcolor': "rgba(15, 21, 53, 0.8)",
                        'borderwidth': 2,
                        'bordercolor': "#1e2a6e",
                        'steps': [
                            {'range': [0, 50], 'color': 'rgba(239, 68, 68, 0.3)'},
                            {'range': [50, 80], 'color': 'rgba(245, 158, 11, 0.3)'},
                            {'range': [80, 100], 'color': 'rgba(16, 185, 129, 0.3)'}
                        ],
                        'threshold': {
                            'line': {'color': "#ef4444", 'width': 4},
                            'thickness': 0.75,
                            'value': 70
                        }
                    }
                )
            ])
            
            fig.update_layout(
                **PLOT_LAYOUT,
                height=400,
                margin=dict(l=40, r=40, t=60, b=40)
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No reminder data available")
    
    # Recent reminders table (fixed styling)
    st.markdown("---")
    st.markdown("### 🔄 Upcoming Reminders")
    if len(reminders_df) > 0:
        # Display dataframe with color highlighting using column_config
        st.dataframe(
            reminders_df.head(10),
            use_container_width=True,
            column_config={
                "Priority": st.column_config.TextColumn(
                    "Priority",
                    help="Priority level of reminder"
                )
            }
        )
    else:
        st.info("No reminders found. Add some in 'Manage Data' tab!")
    
    # Recent contacts
    st.markdown("### 📞 Recent Contacts")
    if len(contacts_df) > 0:
        st.dataframe(contacts_df.head(5), use_container_width=True)
    else:
        st.info("No contacts found. Add some in 'Manage Data' tab!")

elif page == "📝 Manage Data":
    st.markdown("""
    <h1 style="text-align: center; background: linear-gradient(135deg, #3b82f6, #60a5fa); 
               -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
               background-clip: text;">
        📝 Data Management
    </h1>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["📞 Contacts", "⏰ Reminders", "📝 Email Template"])
    
    with tab1:
        st.markdown("### Contact Management")
        
        if Path("data/contacts.csv").exists():
            contacts_df = pd.read_csv("data/contacts.csv")
            
            edited_contacts = st.data_editor(
                contacts_df,
                num_rows="dynamic",
                use_container_width=True
            )
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Save Contacts", type="primary", use_container_width=True):
                    edited_contacts.to_csv("data/contacts.csv", index=False)
                    st.success("✅ Contacts saved successfully!")
                    st.cache_data.clear()
                    st.rerun()
            
            with col2:
                if st.button("➕ Add Sample Contact", use_container_width=True):
                    sample = pd.DataFrame({
                        'Name': ['Sample User'],
                        'Email': ['sample@example.com'],
                        'Timezone': ['EST'],
                        'Department': ['Test']
                    })
                    updated = pd.concat([contacts_df, sample], ignore_index=True)
                    updated.to_csv("data/contacts.csv", index=False)
                    st.success("Sample contact added!")
                    st.rerun()
        else:
            st.warning("No contacts file found. Create one first!")
    
    with tab2:
        st.markdown("### Reminder Management")
        
        if Path("data/reminders.csv").exists():
            reminders_df = pd.read_csv("data/reminders.csv")
            
            if 'Priority' not in reminders_df.columns:
                reminders_df['Priority'] = 'Medium'
            
            edited_reminders = st.data_editor(
                reminders_df,
                num_rows="dynamic",
                use_container_width=True
            )
            
            st.info("💡 For new reminders, set Priority to: High, Medium, or Low")
            
            if st.button("💾 Save Reminders", type="primary", use_container_width=True):
                edited_reminders.to_csv("data/reminders.csv", index=False)
                st.success("✅ Reminders saved successfully!")
                st.cache_data.clear()
                st.rerun()
        else:
            st.warning("No reminders file found. Create one first!")
    
    with tab3:
        st.markdown("### Email Template Editor")
        
        template_path = Path("templates/email_template.html")
        if template_path.exists():
            with open(template_path, 'r', encoding='utf-8') as f:
                current_template = f.read()
            
            st.info("📝 Available placeholders: {Name}, {Reminder_Title}, {Reminder_Date}, {Reminder_Time}, {Message_Body}, {Priority}")
            
            edited_template = st.text_area(
                "Email Template (HTML supported)",
                value=current_template,
                height=400
            )
            
            if st.button("💾 Save Template", type="primary", use_container_width=True):
                with open(template_path, 'w', encoding='utf-8') as f:
                    f.write(edited_template)
                st.success("✅ Template saved!")

elif page == "📧 Send Emails":
    st.markdown("""
    <h1 style="text-align: center; background: linear-gradient(135deg, #3b82f6, #60a5fa); 
               -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
               background-clip: text;">
        📧 Send Emails
    </h1>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    contacts_df = load_contacts_data()
    reminders_df = load_reminders_data()
    
    if len(contacts_df) == 0:
        st.error("❌ No contacts found! Please add contacts in 'Manage Data' tab.")
    elif len(reminders_df) == 0:
        st.error("❌ No reminders found! Please add reminders in 'Manage Data' tab.")
    else:
        st.markdown("### Select Reminders to Send")
        
        st.dataframe(reminders_df, use_container_width=True)
        
        send_option = st.radio(
            "Choose sending option:",
            ["Send All Reminders", "Send Today's Reminders", "Send by Date"],
            horizontal=True
        )
        
        selected_reminders = []
        
        if send_option == "Send All Reminders":
            selected_reminders = list(range(len(reminders_df)))
            st.info(f"📊 Will send {len(selected_reminders)} emails")
        
        elif send_option == "Send Today's Reminders":
            today = datetime.now().strftime("%Y-%m-%d")
            for i, row in reminders_df.iterrows():
                if row['Reminder_Date'] == today:
                    selected_reminders.append(i)
            st.info(f"📊 Found {len(selected_reminders)} reminders for today")
        
        else:
            unique_dates = reminders_df['Reminder_Date'].unique()
            if len(unique_dates) > 0:
                selected_date = st.selectbox("Select Date:", unique_dates)
                for i, row in reminders_df.iterrows():
                    if row['Reminder_Date'] == selected_date:
                        selected_reminders.append(i)
                st.info(f"📊 Found {len(selected_reminders)} reminders for {selected_date}")
            else:
                st.warning("No dates found in reminders")
        
        if selected_reminders and st.button("📧 Send Selected Emails", type="primary", use_container_width=True):
            with st.spinner("Processing emails..."):
                st.success(f"✅ {len(selected_reminders)} emails ready to send")
                
                preview_df = reminders_df.iloc[selected_reminders][['Contact_Name', 'Reminder_Title', 'Reminder_Date', 'Priority']]
                st.dataframe(preview_df, use_container_width=True)
                
                if stats.get('dry_run_mode', True):
                    st.info("🔒 DRY RUN MODE: No real emails were sent")
                    st.caption("To send real emails, set DRY_RUN=False in .env file")
                else:
                    st.warning("⚠️ LIVE MODE: Real emails would be sent here")

elif page == "📈 Reports":
    st.markdown("""
    <h1 style="text-align: center; background: linear-gradient(135deg, #3b82f6, #60a5fa); 
               -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
               background-clip: text;">
        📈 Email Reports
    </h1>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    report_path = Path("outputs/email_report.csv")
    
    if report_path.exists():
        report_df = pd.read_csv(report_path)
        
        # Report statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Emails", len(report_df))
        with col2:
            if 'Status' in report_df.columns:
                success = len(report_df[report_df['Status'].str.contains('Success', na=False)])
                st.metric("Successful", success, delta="✅")
            else:
                st.metric("Successful", "N/A")
        with col3:
            if 'Status' in report_df.columns:
                failed = len(report_df) - success
                st.metric("Failed", failed, delta="❌" if failed > 0 else "")
            else:
                st.metric("Failed", "N/A")
        
        # Status chart
        if 'Status' in report_df.columns:
            st.markdown("### 📊 Email Status Distribution")
            status_counts = report_df['Status'].value_counts()
            
            fig = go.Figure(data=[
                go.Bar(
                    x=status_counts.index,
                    y=status_counts.values,
                    marker_color=['#10b981' if 'Success' in str(x) else '#ef4444' for x in status_counts.index],
                    text=status_counts.values,
                    textposition='auto'
                )
            ])
            
            fig.update_layout(
                **PLOT_LAYOUT,
                title="Email Status Overview",
                xaxis_title="Status",
                yaxis_title="Count",
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### 📋 Detailed Report")
        st.dataframe(report_df, use_container_width=True)
        
        csv = report_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Report as CSV",
            data=csv,
            file_name="email_report.csv",
            mime="text/csv",
            use_container_width=True
        )
    else:
        st.info("📭 No reports generated yet. Send some emails first!")

elif page == "⚙️ Settings":
    st.markdown("""
    <h1 style="text-align: center; background: linear-gradient(135deg, #3b82f6, #60a5fa); 
               -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
               background-clip: text;">
        ⚙️ Settings
    </h1>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### Current Configuration")
    
    col1, col2 = st.columns(2)
    with col1:
        st.json({
            "Mode": "DRY RUN" if stats.get('dry_run_mode', True) else "LIVE",
            "SMTP Server": "smtp.gmail.com",
            "SMTP Port": 587,
            "Email": stats.get('email_address', 'Not set')
        })
    
    with col2:
        if Path(".env").exists():
            with open(".env", 'r') as f:
                env_content = f.read()
                if 'EMAIL_PASSWORD=' in env_content:
                    lines = env_content.split('\n')
                    for i, line in enumerate(lines):
                        if line.startswith('EMAIL_PASSWORD='):
                            lines[i] = 'EMAIL_PASSWORD=******** (hidden)'
                    env_content = '\n'.join(lines)
            st.code(env_content, language="bash")
    
    st.markdown("---")
    st.warning("⚠️ Edit the .env file directly to change settings")
    st.info("💡 After changing .env, restart the application")
    
    st.markdown("### Quick Actions")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Clear Cache", use_container_width=True):
            st.cache_data.clear()
            st.success("Cache cleared! Refresh the page.")
    with col2:
        if st.button("📝 View Logs", use_container_width=True):
            log_path = Path("logs/email_automation.log")
            if log_path.exists():
                with open(log_path, 'r') as f:
                    logs = f.read()[-5000:]
                st.text_area("Recent Logs", logs, height=300)
            else:
                st.info("No logs found")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px; color: #6b7280;">
    <p>🚀 Email Automation System v2.0 | Built with Python & Streamlit | Dark Blue Theme</p>
    <p style="font-size: 12px;">© 2026 All Rights Reserved</p>
</div>
""", unsafe_allow_html=True)
