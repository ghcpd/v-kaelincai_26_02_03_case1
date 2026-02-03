# Resume Photo Processor - Test Runner
# PowerShell script to install dependencies and run tests

Write-Host "================================" -ForegroundColor Cyan
Write-Host "Resume Photo Processor Test Runner" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "[1/4] Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "Found: $pythonVersion" -ForegroundColor Green
Write-Host ""

# Install dependencies
Write-Host "[2/4] Installing dependencies..." -ForegroundColor Yellow
Write-Host "This will install Pillow 8.3.0 (VULNERABLE VERSION)" -ForegroundColor Red
Write-Host ""
pip install -r requirements.txt
Write-Host ""

# Generate sample images
Write-Host "[3/4] Generating sample test images..." -ForegroundColor Yellow
python data\generate_samples.py
Write-Host ""

# Run tests
Write-Host "[4/4] Running tests..." -ForegroundColor Yellow
Write-Host "======================================" -ForegroundColor Cyan
Write-Host "Security Tests (EXPECTED TO FAIL)" -ForegroundColor Red
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

pytest tests/ -v --tb=short

Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "Test Run Complete" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Expected Results:" -ForegroundColor Yellow
Write-Host "  5 Security Tests: FAILED (by design)" -ForegroundColor Red
Write-Host "  3 Basic Tests: PASSED" -ForegroundColor Green
Write-Host ""
Write-Host "See KNOWN_ISSUE.md for fix instructions" -ForegroundColor Yellow
Write-Host ""
