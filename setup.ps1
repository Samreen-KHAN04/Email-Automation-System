# Setup virtual environment script for Windows
Write-Host "Creating virtual environment..." -ForegroundColor Green
python -m venv venv

Write-Host "Activating virtual environment..." -ForegroundColor Green
.\venv\Scripts\Activate

Write-Host "Installing requirements..." -ForegroundColor Green
pip install -r requirements.txt

Write-Host "Setup complete! Run 'streamlit run ui/app.py' to start" -ForegroundColor Green
