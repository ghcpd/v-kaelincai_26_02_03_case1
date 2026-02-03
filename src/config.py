"""Configuration settings for the Resume Photo Processor."""

# Supported image formats
SUPPORTED_FORMATS = ["JPEG", "PNG", "TIFF", "BMP"]

# Output settings
OUTPUT_SIZE = (300, 400)  # Width x Height for resume photos
OUTPUT_QUALITY = 85
OUTPUT_FORMAT = "JPEG"

# Security settings (intentionally missing validation)
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = [".jpg", ".jpeg", ".png", ".tiff", ".tif", ".bmp"]

# NO DEPENDENCY SECURITY SCANNING CONFIGURED (This is the issue!)
ENABLE_SECURITY_SCAN = False
VULNERABILITY_CHECK = False
