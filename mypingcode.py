import asyncio
import platform
import os
from datetime import datetime
from twilio.rest import Client

# Twilio credentials
ACCOUNT_SID = os.environ.get("ACCOUNT_SID")
AUTH_TOKEN = os.environ.get("AUTH_TOKEN")
TWILIO_WHATSAPP = os.environ.get("TWILIO_WHATSAPP")
TARGET_WHATSAPP = os.environ.get("TARGET_WHATSAPP")

client = Client(ACCOUNT_SID, AUTH_TOKEN)

# Ping settings
PING_INTERVAL = 2        # seconds between each ping cycle
DOWN_THRESHOLD = 30      # seconds before alert is sent

# IPs to monitor (IP/Host : Label)
IP_LIST = {
    "8.8.8.8": "Google",
    "www.youtube.com": "YouTube",
    "10.0.4.86": "LOS-LekkiGardensPH5-OLT-001",
    "10.0.4.87": "LOS-LekkiGardensPH5-OLT-002",
    "10.0.4.41": "LOS-EricmoreOLT",
    "10.0.4.21": "LOS-SpringbayOLT",
    "10.0.4.162": "LOS29-OLT-001",
    "10.0.4.160": "LOS-BEACHFRONT-OLT-001",
    "10.0.4.161": "LOS-ATLANTICVILLE-001",
    "10.0.4.138": "LOS-IKONECTT-LEKKIGARDENS2-001",
    "10.0.4.129": "LOSOAMS-ILUPEJU-OLT-001",
    "10.0.4.75": "LOS-NEWHORIZON_OFFICE-OLT-001",
    "10.0.4.96": "LOS-JORAESTATE-OLT-001",
    "10.0.4.97": "LOS-JORAESTATE-OLT-002",
    "10.0.4.149": "LOS-YABACLUSTER3-OLT-001",
    "10.0.4.150": "LOS-YABACLUSTER3-OLT-002",
    "10.0.4.136": "LOS-DIVINEESTATE-OLT-001",
    "10.0.4.91": "LOS-SILVERPOINTESTATE-OLT-002",
    "10.0.4.130": "LOS-SILVERPOINTESTATE-OLT-001",
    "10.0.4.134": "LOSDOLPHINESTATE-OLT-001",
    "10.0.4.128": "LOS-SEASIDEESTATE-OLT-003",
    "10.0.4.125": "LOS-MANORESTATE-OLT-001",
    "10.0.4.126": "LOS-MANORESTATE-OLT-002",
    "10.0.4.129": "LOS-OAM-ILUPEJU-001",
    "10.0.4.69": "LOS-IKONECCT-MIJIL",
    "10.0.4.140": "LOS-MIJIL-OLT-002",
    "10.0.4.132": "LOS-INFINITY-001",
    "10.0.4.133": "LOS-INFINITY-002",
    "10.0.4.131": "LOS-RACKCENTER",
    "10.0.4.117": "LOS-SOUTHDRIFTESTATE-OLT-001",
    "10.0.4.118": "LOS-SOUTHDRIFTESTATE-OLT-002",
    "10.0.4.123": "LOS-OLALEYE-OLT-001",
    "10.0.4.124": "LOS-OLALEYE-OLT-002",
    "10.0.4.110": "LOS-ATUNRASE-OLT-1",
    "10.0.4.17": "Bashorun-Wacs Redundancy Leg",
    "10.0.4.90": "LOS-SunshineEstate-OLT-001",
    "10.0.4.91": "LOS-SunshineEstate-OLT-002",
    "10.0.4.106": "LOS-MILLENIUMGBAGADA-OLT-001",
    "10.0.4.107": "LOS-MILLENIUMGBAGADA-OLT-002",
    "10.0.4.108": "LOS-MILLENIUMGBAGADA-OLT-003",
    "10.0.4.109": "LOS-MILLENIUMGBAGADA-OLT-004",
    "10.0.4.42": "LOS-IKONNECT-OCEANPALM-001",
    "10.0.4.63": "LOS-IKONNECT-OCEANPALM-002",
    "10.0.4.43": "LOS-IKONNECT-CEDARCOUNTY-001",
    "10.0.4.44": "LOS-IKONNECT-CEDARCOUNTY-002",
    "10.0.4.50": "LOS-dideolu-OLT-002",
    "10.0.4.40": "LOS-UNITYHOMES-OLT-001",
    "10.0.4.103": "LOS-UNITYHOMES-OLT-002",
    "10.0.4.48": "LOS-IKONNECTT-BUENAVISTA-002",
    "10.0.4.93": "LOS-OloriMojisolaOnikoyi-001",
    "10.0.4.92": "LOS-ACADIA MEWS Outdoor-OLT",
    "10.0.4.23": "LOS-CWG-OLT",
    "10.0.4.80": "LOS-Chevvy Estate-OLT-001",
    "10.0.4.82": "LOS-United Estates-OLT-001",
    "10.0.4.83": "LOS-UnitedEstates-OLT-002",
    "10.0.4.84": "LOS-UnitedEstates-OLT-003",
    "10.0.4.61": "LOS-OguduGRAOLT",
    "10.0.4.88": "LOS-ChevvyEstate-OLT-002",
    "10.0.4.89": "LOS-ChevvyEstate-OLT-003",
    "10.0.4.74": "LOS-OguduGRAOLT-002",
    "10.0.4.62": "LOS-WhiteOaks-OLT",
    "10.0.4.85": "LOS-Bashorun-OLT",
    "10.0.4.20": "LOS-ACA-OLT",
    "10.0.4.65": "LOS-IDS-OLT-001",
    "10.0.4.66": "LOS-IDS-OLT-002",
    "10.0.4.67": "LOS-IDS-OLT-003",
    "10.0.4.71": "LOS-IDS-OLT-004",
    "10.0.4.72": "LOS-OfficeOLT-001",
    "10.0.4.45": "LOS-Computervillage-OLT-001",
    "10.0.4.46": "LOS-Computervillage-OLT-002",
    "10.0.4.47": "LOS-IKONNECTT-BUENAVISTA-001",
    "10.0.4.52": "LOS-PeacevilleOLT",
    "10.0.4.60": "LOS-AveraOLT-002",
    "10.0.4.59": "LOS01-OLT-001(OADC)",
    "10.0.4.64": "LOS-karimu-OLT-001",
    "10.0.4.51": "LOS-Oriola",
    "10.0.4.78": "LOS-OsborneOLT",
    "10.0.4.79": "LOS-Millenium(Cobranet)OLT",
    "10.0.4.144": "LOS-IKONNECTT-GREENVILLE-002",
    "10.0.4.145": "LOS-IKONNECTT-GREENVILLE-003",
    "10.0.4.132": "LOS-IKONNECTT-INFINITYESTATE-001",
    "10.0.4.133": "LOS-IKONNECTT-INFINITYESTATE-002",
    "10.0.4.148": "LOS-ACADIAGROOVE-001",
    # Test down IP
    "10.0.4.112": "LOS-ATUNRASE-OLT-3 (Test Down)"
}

# Track state for each IP
ip_state = {
    ip: {"last_seen_up": datetime.now(), "alert_sent": False}
    for ip in IP_LIST
}

def send_whatsapp_alert(ip):
    """Send a WhatsApp alert via Twilio."""
    label = IP_LIST[ip]
    body = f"ALERT 🚨\nDevice DOWN: {label} ({ip})\nTime: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    try:
        message = client.messages.create(
            from_=TWILIO_WHATSAPP,
            body=body,
            to=TARGET_WHATSAPP
        )
        print(f"[ALERT SENT] {ip} - {label} | SID: {message.sid}")
    except Exception as e:
        print(f"[ERROR] Failed to send alert for {ip}: {e}")

async def ping_host(ip):
    """Ping a single host and return True if reachable."""
    count_flag = "-n" if platform.system().lower() == "windows" else "-c"
    timeout_flag = "-w" if platform.system().lower() == "windows" else "-W"
    cmd = f"ping {count_flag} 1 {timeout_flag} 1 {ip}"
    proc = await asyncio.create_subprocess_shell(
        cmd,
        stdout=asyncio.subprocess.DEVNULL,
        stderr=asyncio.subprocess.DEVNULL
    )
    await proc.communicate()
    return proc.returncode == 0

async def monitor():
    """Main monitoring loop."""
    while True:
        tasks = [ping_host(ip) for ip in IP_LIST]
        results = await asyncio.gather(*tasks)

        for idx, ip in enumerate(IP_LIST):
            is_up = results[idx]
            now = datetime.now()

            if is_up:
                ip_state[ip]["last_seen_up"] = now
                ip_state[ip]["alert_sent"] = False
                print(f"[UP] {IP_LIST[ip]} ({ip})")
            else:
                elapsed = (now - ip_state[ip]["last_seen_up"]).total_seconds()
                if elapsed > DOWN_THRESHOLD and not ip_state[ip]["alert_sent"]:
                    send_whatsapp_alert(ip)
                    ip_state[ip]["alert_sent"] = True
                print(f"[DOWN] {IP_LIST[ip]} ({ip}) - down for {elapsed:.1f}s")

        await asyncio.sleep(PING_INTERVAL)

if __name__ == "__main__":
    try:
        asyncio.run(monitor())
    except KeyboardInterrupt:
        print("\n[EXIT] Monitoring stopped by user.")
