# Apartment Management System Setup Script for Windows
# This script sets up the development environment

Write-Host "Apartment Management System Setup" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python is installed: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Python 3 is not installed. Please install Python 3.8 or higher." -ForegroundColor Red
    exit 1
}

# Check if pip is installed
try {
    $pipVersion = python -m pip --version 2>&1
    Write-Host "pip is installed: $pipVersion" -ForegroundColor Green
} catch {
    Write-Host "pip is not installed. Please install pip." -ForegroundColor Red
    exit 1
}

# Create virtual environment if it doesn't exist
if (-Not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Upgrade pip
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

# Create .env file if it doesn't exist
if (-Not (Test-Path ".env")) {
    Write-Host "Creating .env file..." -ForegroundColor Yellow
    $envContent = @"
# Django Settings
SECRET_KEY=your-secret-key-change-this-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Settings (SQLite for development)
DATABASE_URL=sqlite:///db.sqlite3

# Email Settings
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-email-password
DEFAULT_FROM_EMAIL=noreply@apartmentmanagement.com

# Redis Settings (Optional, for caching)
REDIS_URL=redis://127.0.0.1:6379/1

# SMS Settings (Optional)
SMS_API_KEY=your-sms-api-key
SMS_API_SECRET=your-sms-api-secret
"@
    $envContent | Out-File -FilePath ".env" -Encoding UTF8
    Write-Host ".env file created" -ForegroundColor Green
} else {
    Write-Host ".env file already exists" -ForegroundColor Green
}

# Run migrations
Write-Host "Running database migrations..." -ForegroundColor Yellow
python manage.py makemigrations
python manage.py migrate

# Create superuser
Write-Host "Creating superuser..." -ForegroundColor Yellow
Write-Host "Please create a superuser account:" -ForegroundColor Cyan
python manage.py createsuperuser

# Create sample data
$createSample = Read-Host "Would you like to create sample data? (y/n)"
if ($createSample -eq "y" -or $createSample -eq "Y") {
    Write-Host "Creating sample data..." -ForegroundColor Yellow
    python manage.py create_sample_data
    Write-Host "Sample data created" -ForegroundColor Green
}

# Collect static files
Write-Host "Collecting static files..." -ForegroundColor Yellow
python manage.py collectstatic --noinput

Write-Host ""
Write-Host "======================================" -ForegroundColor Green
Write-Host "Setup completed successfully!" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Green
Write-Host ""
Write-Host "To start the development server:" -ForegroundColor Cyan
Write-Host "  1. Activate virtual environment: venv\Scripts\Activate.ps1" -ForegroundColor Yellow
Write-Host "  2. Run server: python manage.py runserver" -ForegroundColor Yellow
Write-Host "  3. Open browser: http://127.0.0.1:8000/" -ForegroundColor Yellow
Write-Host ""
Write-Host "Admin panel: http://127.0.0.1:8000/admin/" -ForegroundColor Yellow
Write-Host "API documentation: http://127.0.0.1:8000/api-auth/" -ForegroundColor Yellow
Write-Host ""
Write-Host "Happy coding!" -ForegroundColor Green
