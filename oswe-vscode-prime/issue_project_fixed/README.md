# issue_project_fixed

This repository contains a fixed version of the resume photo image processor that addresses a critical security vulnerability (CVE-2021-34552) present in older Pillow versions (< 8.3.2).

Quick start:

- Create/activate a virtual environment (or run the included PowerShell script on Windows):
  - Windows: `.














- Improved security report to list known vulnerabilities and recommendations- Blocked TIFF processing when running a vulnerable Pillow- Enabled security scanning configuration (`ENABLE_SECURITY_SCAN = True`)- Implemented `is_pillow_secure()` using robust version comparison- Upgraded Pillow to `>= 8.3.2` (patches CVE-2021-34552)What was fixed:  - `pytest tests -v`- Run tests:  - `pip install -r requirements.txt`- Install dependencies:un_tests.ps1`