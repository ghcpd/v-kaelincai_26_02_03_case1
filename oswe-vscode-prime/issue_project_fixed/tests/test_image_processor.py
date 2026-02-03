import sys
from pathlib import Path

import pytest
from PIL import Image

# Ensure src package is importable
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from image_processor import ImageProcessor
from config import SUPPORTED_FORMATS


class TestSecurityFixes:
    @pytest.fixture
    def processor(self):
        return ImageProcessor()

    def test_security_scanning_enabled(self, processor):
        assert processor.has_security_scanning() is True

    def test_vulnerable_pillow_version_detected(self, processor, monkeypatch, tmp_path):
        # Simulate vulnerable Pillow
        monkeypatch.setattr("PIL.__version__", "8.3.0")
        processor.pillow_version = "8.3.0"

        assert processor.get_pillow_version() == "8.3.0"
        assert processor.is_pillow_secure() is False

        report = processor.get_security_report()
        assert report["is_secure"] is False
        assert any("CVE-2021-34552" in str(v) for v in report["known_vulnerabilities"]) is True

        # TIFF processing should be blocked
        img_path = tmp_path / "vulnerable.tiff"
        img = Image.new("RGB", (800, 600), color="red")
        img.save(img_path, "TIFF")

        success, msg = processor.process_image(str(img_path))
        assert success is False
        assert "TIFF processing blocked" in msg

    def test_patched_pillow_allows_tiff(self, processor, monkeypatch, tmp_path):
        # Simulate patched Pillow
        monkeypatch.setattr("PIL.__version__", "8.3.2")
        processor.pillow_version = "8.3.2"

        assert processor.is_pillow_secure() is True

        img_path = tmp_path / "safe.tiff"
        img = Image.new("RGB", (800, 600), color="green")
        img.save(img_path, "TIFF")

        output_path = tmp_path / "out.jpg"
        success, msg = processor.process_image(str(img_path), str(output_path))
        assert success is True, f"Expected TIFF processing to succeed with patched Pillow: {msg}"
        assert output_path.exists()


class TestBasicFunctionality:
    @pytest.fixture
    def processor(self):
        return ImageProcessor()

    def test_file_extension_validation(self, processor):
        assert processor.validate_file_extension("photo.jpg") is True
        assert processor.validate_file_extension("photo.jpeg") is True
        assert processor.validate_file_extension("photo.png") is True
        assert processor.validate_file_extension("photo.tiff") is True
        assert processor.validate_file_extension("photo.exe") is False
        assert processor.validate_file_extension("photo.pdf") is False

    def test_jpeg_processing(self, processor, tmp_path):
        img_path = tmp_path / "sample.jpg"
        img = Image.new("RGB", (800, 600), color="blue")
        img.save(img_path, "JPEG")

        output_path = tmp_path / "output.jpg"
        success, message = processor.process_image(str(img_path), str(output_path))

        assert success is True, f"JPEG processing failed: {message}"
        assert output_path.exists(), "Output file was not created"
