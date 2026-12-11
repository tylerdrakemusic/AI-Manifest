from pathlib import Path

from packaging.requirements import Requirement
from packaging.version import Version


REQUIREMENTS_PATH = Path(__file__).resolve().parents[1] / "requirements.txt"


def _requirement_for(package_name: str) -> Requirement:
    for line in REQUIREMENTS_PATH.read_text(encoding="utf-8").splitlines():
        requirement_text = line.split("#", 1)[0].strip()
        if not requirement_text:
            continue
        requirement = Requirement(requirement_text)
        if requirement.name.lower() == package_name.lower():
            return requirement
    raise AssertionError(f"Missing requirement for {package_name}")


def test_mcp_dependency_excludes_the_audited_affected_version() -> None:
    mcp = _requirement_for("mcp").specifier

    assert not mcp.contains("1.28.1")
    assert not mcp.contains("1.29.0")
    assert mcp.contains("1.30.0")


def test_ai_manifest_venv_dependencies_exclude_audited_affected_versions() -> None:
    vulnerable_to_fixed = {
        "anyio": ("4.13.0", "4.14.2"),
        "certifi": ("2026.4.22", "2026.10.18"),
        "idna": ("3.13", "3.15"),
        "pip": ("26.1.1", "26.1.2"),
        "pytest": ("8.4.2", "9.0.3"),
        "pyjwt": ("2.14.0", "2.15.0"),
        "setuptools": ("65.5.0", "84.1.0"),
        "urllib3": ("2.6.3", "2.8.0"),
        "werkzeug": ("3.1.8", "3.1.9"),
    }

    for package, (vulnerable, fixed) in vulnerable_to_fixed.items():
        specifier = _requirement_for(package).specifier
        assert not specifier.contains(Version(vulnerable)), (
            f"{package} requirement still allows vulnerable {vulnerable}"
        )
        assert specifier.contains(Version(fixed)), (
            f"{package} requirement excludes fixed {fixed}"
        )