import re
import sys

def validate_token(name: str, symbol: str, description: str, links: list[str]) -> list[str]:
    issues = []

    if not name or len(name.strip()) < 2:
        issues.append("Name is too short (min 2 chars).")
    if not re.fullmatch(r"[A-Z0-9]{2,10}", symbol.strip().upper()):
        issues.append("Symbol should be 2-10 alphanumeric characters.")
    if len(description.strip()) < 15:
        issues.append("Description is too short for community trust.")
    if len(links) == 0:
        issues.append("No social or website links provided.")

    bad_patterns = [r"\bguaranteed\b", r"\b100x\b", r"\brisk-free\b"]
    for pat in bad_patterns:
        if re.search(pat, description, re.IGNORECASE):
            issues.append(f"Avoid hype phrase matching: {pat}")

    return issues

if __name__ == "__main__":
    sample_links = ["https://x.com/chainsniper2"]
    problems = validate_token(
        name="Sample Launch",
        symbol="SMPL",
        description="Community-driven experiment with transparent launch notes.",
        links=sample_links,
    )
    if problems:
        print("Issues found:")
        for p in problems:
            print(f"- {p}")
        sys.exit(1)
    print("Pre-launch checks passed.")
