#!/usr/bin/env python3
"""Educational, rule-based URL risk checker. No network requests are made."""

import ipaddress
import re
from urllib.parse import urlparse

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd",
    "cutt.ly", "ow.ly", "buff.ly"
}
SUSPICIOUS_WORDS = {
    "login", "verify", "account", "update", "secure",
    "password", "banking", "confirm", "signin", "wallet"
}


def inspect_url(raw_url: str) -> dict:
    """Return a heuristic risk score and the reasons behind it."""
    value = raw_url.strip()
    if not value:
        raise ValueError("Please enter a URL.")

    candidate = value if "://" in value else "https://" + value
    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()

    if not host or "." not in host:
        raise ValueError("That does not look like a valid domain or URL.")

    score = 0
    reasons = []

    def flag(points: int, reason: str) -> None:
        nonlocal score
        score += points
        reasons.append(reason)

    if parsed.scheme.lower() == "http":
        flag(10, "Uses HTTP instead of encrypted HTTPS.")

    if "@" in parsed.netloc:
        flag(20, "Contains an @ symbol in the address.")

    try:
        ipaddress.ip_address(host)
        flag(25, "Uses an IP address instead of a domain name.")
    except ValueError:
        pass

    if host in SHORTENERS:
        flag(15, "Uses a URL-shortening service.")

    if host.startswith("xn--") or ".xn--" in host:
        flag(15, "Contains an internationalized/punycode domain.")

    if len(value) > 100:
        flag(10, "Unusually long URL.")

    if host.count(".") >= 4:
        flag(10, "Contains many subdomains.")

    if re.search(r"[^a-zA-Z0-9.-]", host):
        flag(10, "Domain contains unusual characters.")

    words_found = sorted(word for word in SUSPICIOUS_WORDS if word in value.lower())
    if words_found:
        flag(10, "Contains sensitive keywords: " + ", ".join(words_found) + ".")

    score = min(score, 100)
    if score >= 40:
        verdict = "HIGH RISK"
    elif score >= 20:
        verdict = "SUSPICIOUS"
    else:
        verdict = "LOWER RISK"

    if not reasons:
        reasons.append("No basic warning signs were detected by these rules.")

    return {"url": value, "score": score, "verdict": verdict, "reasons": reasons}


def main() -> None:
    print("=" * 52)
    print("          PHISHING URL DETECTION SYSTEM")
    print("=" * 52)
    print("Educational rule-based checker (offline)\n")

    while True:
        url = input("Enter a URL (or type 'exit'): ").strip()
        if url.lower() == "exit":
            print("Goodbye!")
            break

        try:
            result = inspect_url(url)
            print(f"\nVerdict: {result['verdict']}")
            print(f"Risk score: {result['score']}/100")
            print("Reasons:")
            for reason in result["reasons"]:
                print(f"  - {reason}")
            print("\nNote: This is a basic heuristic, not a guarantee of safety.\n")
        except ValueError as error:
            print(f"Input error: {error}\n")


if __name__ == "__main__":
    main()
