"""Configuration settings for the Resume Photo Processor - FIXED VERSION."""

# Supported image formats
SUPPORTED_FORMATS = ["JPEG", "PNG", "TIFF", "BMP"]

# Output settings
OUTPUT_SIZE = (300, 400)  # Width x Height for resume photos
OUTPUT_QUALITY = 85
OUTPUT_FORMAT = "JPEG"

# Security settings - NOW PROPERLY CONFIGURED
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = [".jpg", ".jpeg", ".png", ".tiff", ".tif", ".bmp"]

# FIXED: Enable dependency security scanning (was disabled)
ENABLE_SECURITY_SCAN = True
VULNERABILITY_CHECK = True

# Known vulnerability database for Pillow
# Maps Pillow versions to their known vulnerabilities
PILLOW_VULNERABILITIES = {
    "8.3.0": [
        {
            "cve": "CVE-2021-34552",
            "description": "Buffer overflow in TIFF processing",
            "severity": "HIGH",
            "affected_versions": "<8.3.2",
            "fixed_version": "8.3.2",
            "details": "Remote code execution possible when processing specially crafted TIFF files"
        }
    ],
    "8.3.1": [
        {
            "cve": "CVE-2021-34552",
            "description": "Buffer overflow in TIFF processing",
            "severity": "HIGH",
            "affected_versions": "<8.3.2",
            "fixed_version": "8.3.2",
            "details": "Remote code execution possible when processing specially crafted TIFF files"
        }
    ],
}

# Minimum safe version for Pillow
PILLOW_MIN_SAFE_VERSION = "8.3.2"
