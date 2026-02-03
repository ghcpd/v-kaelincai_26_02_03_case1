from packaging.version import Version, InvalidVersion
import PIL
from PIL import Image
from .config import ENABLE_SECURITY_SCAN, VULNERABILITY_CHECK

CVE_VULNERABLE_VERSION = Version("8.3.2")

class ImageProcessor:
    def __init__(self):
        pass

    def is_pillow_secure(self) -> bool:
        """Return True if installed Pillow is >= fixed version."""
        try:
            ver = Version(PIL.__version__)
        except InvalidVersion:
            return False
        return ver >= CVE_VULNERABLE_VERSION

    def get_security_report(self):
        report = {"pillow_version": PIL.__version__, "vulnerabilities": []}
        if not self.is_pillow_secure():
            report["vulnerabilities"].append({"cve": "CVE-2021-34552", "info": "Upgrade to >= 8.3.2"})
        return report

    def process_image(self, path: str) -> Image.Image:
        if ENABLE_SECURITY_SCAN and VULNERABILITY_CHECK:
            if path.lower().endswith('.tiff') or path.lower().endswith('.tif'):
                if not self.is_pillow_secure():
                    raise RuntimeError("TIFF processing blocked: vulnerable Pillow version detected")
        return Image.open(path)
