# Test runner for ImageProcessor - Fixed Version
# Runs pytest with verbose output

Write-Host "================================" -ForegroundColor Cyan
Write-Host "Image Processor Test Suite" -ForegroundColor Cyan
Write-Host "Fixed Version - CVE-2021-34552 Patched" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Run pytest with verbose output
python -m pytest tests/ -v --tb=short

# Print summary
Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "Test run complete!" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
