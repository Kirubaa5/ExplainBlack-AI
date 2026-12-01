Write-Host "Setting up ExplainBack AI..."
if (!(Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created .env from .env.example. Please configure your API keys."
}
python -m venv venv
Write-Host "Virtual environment created."
& "venv\Scripts\python.exe" -m pip install --upgrade pip
& "venv\Scripts\python.exe" -m pip install -r backend/requirements.txt
Write-Host "Setup completed successfully."
