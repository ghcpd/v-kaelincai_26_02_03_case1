"""Sample photo generator for testing.

Run this script to generate sample test images.
"""

from PIL import Image
from pathlib import Path


def create_sample_images():
    """Create sample images for testing."""
    data_dir = Path(__file__).parent
    
    # Create a sample JPEG
    jpeg_path = data_dir / "sample_photo.jpg"
    img_jpeg = Image.new("RGB", (800, 600), color=(70, 130, 180))
    img_jpeg.save(jpeg_path, "JPEG", quality=85)
    print(f"Created: {jpeg_path}")
    
    # Create a sample PNG
    png_path = data_dir / "sample_photo.png"
    img_png = Image.new("RGB", (800, 600), color=(100, 149, 237))
    img_png.save(png_path, "PNG")
    print(f"Created: {png_path}")
    
    # Create a sample TIFF (potentially vulnerable)
    tiff_path = data_dir / "sample_photo.tiff"
    img_tiff = Image.new("RGB", (800, 600), color=(220, 20, 60))
    img_tiff.save(tiff_path, "TIFF")
    print(f"Created: {tiff_path}")
    print("\nWARNING: TIFF files processed with Pillow 8.3.0 may trigger CVE-2021-34552!")


if __name__ == "__main__":
    create_sample_images()
