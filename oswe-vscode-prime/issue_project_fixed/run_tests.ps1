# Run tests for issue_project_fixed
# Creates a virtual environment, installs requirements, and runs pytest

$env:VENV_DIR = "$PSScriptRoot\.venv"
if (-Not (Test-Path $env:VENV_DIR)) {
    python -m venv $env:VENV_DIR
}

# Activate venv
$activate = Join-Path $env:VENV_DIR "Scripts\Activate.ps1"
. $activate

# Upgrade pip and install requirements
python -m pip install --upgrade pip
pip install -r "$PSScriptRoot\requirements.txt"

# Run pytest
pytest "$PSScriptRoot\tests" -v
