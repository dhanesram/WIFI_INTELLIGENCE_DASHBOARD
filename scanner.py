from pywifi import PyWiFi, const
import time


def scan_wifi():
    try:
        wifi = PyWiFi()

        interfaces = wifi.interfaces()

        if not interfaces:
            print("No Wi-Fi adapter found.")
            return []

        iface = interfaces[0]

        if iface.status() == const.IFACE_INACTIVE:
            print("Wi-Fi adapter is OFF.")
            return []

        iface.scan()

        time.sleep(5)

        results = iface.scan_results()

        print(f"Networks detected: {len(results)}")

        networks = []
        seen = set()

        for net in results:

            ssid = net.ssid.strip() if net.ssid else ""

            if ssid == "":
                continue

            if net.bssid in seen:
                continue

            seen.add(net.bssid)

            networks.append({
                "ssid": ssid,
                "bssid": net.bssid.rstrip(":"),
                "signal": net.signal,
                "auth": str(net.akm)
            })

        return networks

    except Exception as e:
        print("Scan Error:", e)
        return []


if __name__ == "__main__":

    while True:

        print("\nScanning...\n")

        networks = scan_wifi()

        if not networks:
            print("No Wi-Fi networks detected.")

        for n in networks:

            print(f"SSID   : {n['ssid']}")
            print(f"BSSID  : {n['bssid']}")
            print(f"Signal : {n['signal']} dBm")
            print(f"Auth   : {n['auth']}")
            print("-" * 40)

        time.sleep(5)