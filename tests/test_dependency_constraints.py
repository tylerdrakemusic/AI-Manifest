from pathlib import Path

from packaging.requirements import Requirement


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