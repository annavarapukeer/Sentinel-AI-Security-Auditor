# tools/network_scanner.py
import subprocess

def scan_url(url: str) -> str:
    print(f"🌐 [Sentinel] Scanning URL: {url}")
    try:
        # Simple scan to find open ports and service versions
        # -F is fast scan, -sV is service version detection
        result = subprocess.run(
            ["nmap", "-F", "-sV", url],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=120 # Timeout after 2 mins
        )
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return f"Error running Nmap: {str(e)}"