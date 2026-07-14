
from difflib import SequenceMatcher


def determine_security(auth):
    """
    Determine security type
    from PyWiFi AKM values.
    """

    auth = str(auth)

    if auth == "[]" or auth == "":
        return "OPEN"

    if "8" in auth:
        return "WPA3"

    if "4" in auth:
        return "WPA2"

    if "3" in auth:
        return "WPA"

    return "UNKNOWN"


def signal_quality(signal):
    """
    Convert RSSI to quality label.
    """

    if signal >= -50:
        return "Excellent"

    if signal >= -60:
        return "Good"

    if signal >= -70:
        return "Fair"

    return "Poor"


def similarity(a, b):
    """
    Compare two SSIDs.
    """

    return SequenceMatcher(
        None,
        a.lower(),
        b.lower()
    ).ratio()


def calculate_base_risk(security):
    """
    Base risk score based on security type.
    """

    if security == "OPEN":
        return 80

    if security == "WPA":
        return 60

    if security == "UNKNOWN":
        return 50

    if security == "WPA2":
        return 20

    if security == "WPA3":
        return 5

    return 50


def risk_level(score):
    """
    Convert score into risk category.
    """

    if score >= 70:
        return "High"

    if score >= 40:
        return "Medium"

    return "Low"


def analyze_networks(networks):
    """
    Analyze scanned Wi-Fi networks.
    """

    analyzed = []

    ssid_count = {}

    # Count SSID occurrences

    for network in networks:

        ssid = network["ssid"]

        if ssid:

            ssid_count[ssid] = (
                ssid_count.get(ssid, 0) + 1
            )

    # Analyze each network

    for network in networks:

        ssid = network["ssid"]

        security = determine_security(
            network["auth"]
        )

        signal = network["signal"]

        quality = signal_quality(
            signal
        )

        score = calculate_base_risk(
            security
        )

        reasons = []

        # Open network

        if security == "OPEN":

            reasons.append(
                "Open Network"
            )

        # Hidden SSID

        if not ssid:

            reasons.append(
                "Hidden SSID"
            )

            score += 5

        # Duplicate SSID

        if (
            ssid
            and ssid_count.get(ssid, 0) > 1
        ):

            reasons.append(
                "Duplicate SSID"
            )

            score += 10

        # Similar SSID detection

        for other in networks:

            if other == network:
                continue

            other_ssid = other["ssid"]

            if (
                not ssid
                or not other_ssid
            ):
                continue

            sim = similarity(
                ssid,
                other_ssid
            )

            if (
                sim > 0.85
                and ssid != other_ssid
            ):

                reasons.append(
                    f"Similar to '{other_ssid}'"
                )

                score += 10

                break

        score = min(score, 100)

        analyzed.append({

            "ssid":
                ssid
                if ssid
                else "[Hidden]",

            "bssid":
                network["bssid"],

            "signal":
                signal,

            "signal_quality":
                quality,

            "security":
                security,

            "risk_score":
                score,

            "risk_level":
                risk_level(score),

            "reasons":
                reasons

        })

    analyzed.sort(
        key=lambda x:
        x["risk_score"],
        reverse=True
    )

    return analyzed


if __name__ == "__main__":

    sample = [
        {
            "ssid": "CoffeeShop",
            "bssid": "AA:BB:CC",
            "signal": -55,
            "auth": "[]"
        }
    ]

    results = analyze_networks(
        sample
    )

    for item in results:
        print(item)

