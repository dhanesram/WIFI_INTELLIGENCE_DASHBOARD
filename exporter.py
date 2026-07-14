
import csv
from datetime import datetime


def export_csv_report(networks):
    """
    Export analyzed Wi-Fi networks
    into a CSV report.

    Returns:
        filename (str)
    """

    filename = (
        f"wifi_report_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        f".csv"
    )

    with open(
        filename,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "SSID",
            "BSSID",
            "Signal",
            "Signal Quality",
            "Security",
            "Risk Score",
            "Risk Level",
            "Reasons"
        ])

        for network in networks:

            writer.writerow([
                network["ssid"],
                network["bssid"],
                network["signal"],
                network["signal_quality"],
                network["security"],
                network["risk_score"],
                network["risk_level"],
                ", ".join(
                    network["reasons"]
                )
            ])

    return filename


if __name__ == "__main__":

    sample_networks = [

        {
            "ssid": "OfficeWiFi",
            "bssid": "AA:BB:CC:DD:EE:FF",
            "signal": -50,
            "signal_quality": "Excellent",
            "security": "WPA2",
            "risk_score": 20,
            "risk_level": "Low",
            "reasons": []
        },

        {
            "ssid": "Free_WiFi",
            "bssid": "11:22:33:44:55:66",
            "signal": -70,
            "signal_quality": "Fair",
            "security": "OPEN",
            "risk_score": 80,
            "risk_level": "High",
            "reasons": [
                "Open Network"
            ]
        }

    ]

    report = export_csv_report(
        sample_networks
    )

    print(
        f"Report generated: {report}"
    )

