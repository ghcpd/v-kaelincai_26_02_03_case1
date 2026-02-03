"""Configuration settings for the fixed Resume Photo Processor.

Security scanning is enabled by default in the fixed project.
"""

# Supported image formats
SUPPORTED_FORMATS = ["JPEG", "PNG", "TIFF", "BMP"]

# Output settings
OUTPUT_SIZE = (300, 400)  # Width x Height for resume photos
OUTPUT_QUALITY = 85
OUTPUT_FORMAT = "JPEG"

# File/size settings
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = [".jpg", ".jpeg", ".png", ".tiff", ".tif", ".bmp"]

# Security settings - ENABLED by default in the fixed project
ENABLE_SECURITY_SCAN = True
VULNERABILITY_CHECK = True

# Minimum safe package versions (used by security checks)
# CVE-2021-34552 affects Pillow < 8.3.2
SECURE_MINIMUM_VERSIONS = {
    "Pillow": "8.3.2",
}
