
from urllib.parse import urlparse


def is_ip_address(domain):
    import ipaddress

    try:
        ipaddress.ip_address(domain)
        return True
    except ValueError:
        return False


def analyze_url(url):

    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    parsed_url = urlparse(url)

    # Initialize variables first
    risk_score = 0
    warnings = []

    # Check HTTPS
    if parsed_url.scheme != "https":
        risk_score += 20
        warnings.append("HTTPS ашиглаагүй байна")

    # Check domain
    if not parsed_url.hostname:
        risk_score += 50
        warnings.append("Domain олдсонгүй")

    # Check IP address
    if parsed_url.hostname and is_ip_address(parsed_url.hostname):
        risk_score += 30
        warnings.append("URL нь IP address ашиглаж байна")

    # Check suspicious keywords
    suspicious_words = [
        "login",
        "verify",
        "account",
        "password",
        "bank",
        "secure"
    ]

    for word in suspicious_words:
        if word in url.lower():
            risk_score += 10
            warnings.append(f"Сэжигтэй түлхүүр үг: {word}")

    risk_score = min(risk_score, 100)

    return {
        "url": url,
        "domain": parsed_url.hostname,
        "risk_score": risk_score,
        "warnings": warnings
    }
if __name__ == "__main__":
    test_url = "192.168.1.1/login"

    result = analyze_url(test_url)

    print("SafeLink URL Analyzer")
    print("---------------------")

    for key, value in result.items():
        print(f"{key}: {value}")