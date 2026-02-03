# Resume Photo Processor

A minimal image processing service for resume photos that **intentionally contains a security vulnerability** for demonstration and testing purposes.

## ⚠️ WARNING: VULNERABLE PROJECT

**This project deliberately uses Pillow 8.3.0, which contains CVE-2021-34552 (High Severity).**

- **CVE-2021-34552**: Buffer overflow vulnerability in TIFF file processing
- **Risk**: Remote code execution, denial of service
- **DO NOT USE IN PRODUCTION**

## Project Overview

This is an educational/testing project that simulates a common security issue: **outdated third-party dependencies with known vulnerabilities**.

### Scenario

An online resume generation website allows users to upload photos. The backend uses Pillow 8.3.0 for image processing (resizing, format conversion). Security scanning has discovered the system is vulnerable to CVE-2021-34552.

### The Issues (Intentionally Planted)

1. **Vulnerable Dependency**: Uses Pillow 8.3.0 (should be >= 8.3.2)
2. **No Security Validation**: Missing version checks and vulnerability scanning
3. **Misleading Security Report**: `is_pillow_secure()` always returns True
4. **No Dependency Scanning**: Security scanning is disabled in configuration
5. **Unsafe TIFF Processing**: Processes TIFF files without validation on vulnerable version

## Project Structure

```
resume_photo_processor/
├── src/
│   ├── __init__.py
│   ├── config.py              # Configuration (security scanning disabled)
│   └── image_processor.py     # Core processor (vulnerable version)
├── tests/
│   ├── __init__.py
│   ├── test_image_processor.py  # Tests that expose the issues
│   └── test_data/
├── data/
│   ├── generate_samples.py    # Generate test images
│   ├── sample_photo.jpg
│   ├── sample_photo.png
│   └── sample_photo.tiff      # ⚠️ Risky format with vulnerable Pillow
├── requirements.txt           # ⚠️ Contains vulnerable Pillow==8.3.0
├── run_tests.ps1             # PowerShell script to run tests
├── README.md                  # This file
└── KNOWN_ISSUE.md            # Detailed issue documentation
```

## Setup & Installation

### Prerequisites

- Python 3.8 or higher
- pip
- Windows 11 (or PowerShell Core on other platforms)

### Installation Steps

1. **Navigate to project directory**:
   ```powershell
   cd c:\BugBash\issue_project\resume_photo_processor
   ```

2. **Create virtual environment** (recommended):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Generate sample test images** (optional):
   ```powershell
   python data\generate_samples.py
   ```

## Running Tests

### Quick Run (PowerShell Script)

```powershell
.\run_tests.ps1
```

This script will:
1. Install dependencies
2. Run all tests with verbose output
3. Show which tests FAIL (exposing the security issues)

### Manual Test Execution

```powershell
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src --cov-report=term-missing

# Run only security tests (these will FAIL)
pytest tests/test_image_processor.py::TestSecurityIssues -v

# Run only functional tests (these should PASS)
pytest tests/test_image_processor.py::TestBasicFunctionality -v
```

## Expected Test Results

### Tests That Will FAIL (By Design) ❌

These tests expose the security vulnerabilities:

1. **`test_vulnerable_pillow_version`**: Detects Pillow 8.3.0 is vulnerable
2. **`test_security_check_implementation`**: Exposes that `is_pillow_secure()` returns wrong value
3. **`test_security_scanning_enabled`**: Shows no security scanning is configured
4. **`test_tiff_file_processing_without_validation`**: Demonstrates unsafe TIFF processing
5. **`test_security_report_accuracy`**: Proves security report is misleading

### Tests That Should PASS ✅

These verify basic functionality works:

1. **`test_processor_initialization`**: Processor initializes correctly
2. **`test_file_extension_validation`**: Extension validation works
3. **`test_jpeg_processing`**: JPEG images process correctly

## Understanding the Vulnerability

### CVE-2021-34552 Details

- **Affected Versions**: Pillow < 8.3.2
- **Vulnerability Type**: Buffer overflow in LibTIFF (CVFTiffDecoder.c)
- **Attack Vector**: Specially crafted TIFF files
- **Impact**: 
  - Denial of Service (application crash)
  - Potential Remote Code Execution
  - Memory corruption

### How to Reproduce

1. Run the tests: `pytest tests/ -v`
2. Observe 5 security tests failing
3. Check test output for detailed vulnerability explanations
4. Review `KNOWN_ISSUE.md` for fix recommendations

## Fixing the Issues

See [KNOWN_ISSUE.md](KNOWN_ISSUE.md) for:
- Detailed problem analysis
- Root cause explanation
- Step-by-step fix instructions
- Prevention strategies

**Quick Fix**: Upgrade Pillow to >= 8.3.2 in `requirements.txt`

## Security Scanning Tools

To detect these issues automatically, consider:

- **pip-audit**: Scan Python dependencies for known vulnerabilities
  ```powershell
  pip install pip-audit
  pip-audit
  ```

- **Safety**: Check for security vulnerabilities
  ```powershell
  pip install safety
  safety check
  ```

- **Bandit**: Find common security issues in Python code
  ```powershell
  pip install bandit
  bandit -r src/
  ```

## License

This is an educational project for security testing purposes only.

## Disclaimer

This project contains intentional security vulnerabilities for educational purposes. Never use this code in production or any real-world application.
