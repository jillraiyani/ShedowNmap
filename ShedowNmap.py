import subprocess
import time
import sys
from colorama import Fore, Style, init
from tqdm import tqdm

init(autoreset=True)

# ===================== BANNER =====================

banner = f"""
{Fore.GREEN}
███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗
██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║
███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║
╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║
███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝
╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝  ╚══╝╚══╝

{Fore.CYAN}        NMAP Recon Automator v2.0
{Fore.YELLOW}        Built by ShadowHunter
{Style.RESET_ALL}
"""

print(banner)

# ===================== LOADING =====================

def loading(msg):
    print(Fore.MAGENTA + msg, end="")
    for _ in range(4):
        sys.stdout.flush()
        time.sleep(0.3)
        print(".", end="")
    print("\n")

loading("[+] Initializing Recon Engine")
loading("[+] Loading Scan Modules")
loading("[+] Preparing Target Pipeline")

# ===================== INPUT FILE =====================

file_path = input(Fore.BLUE + "ENTER THE FILE YOU WANT TO SCAN: ")

with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
    lines = f.readlines()

subdomains = [line.strip() for line in lines if line.strip()]

# ===================== SCAN MODE =====================

print(Fore.CYAN + "\nChoose Scan Type:")
print("1 → Fast Scan (Top 100 Ports)")
print("2 → Version Scan (Service Detection)")
print("3 → Full Port Scan")

scan_choice = input("Enter choice (1/2/3): ")

if scan_choice == "1":
    scan_flag = "-F"
elif scan_choice == "2":
    scan_flag = "-sV"
elif scan_choice == "3":
    scan_flag = "-p-"
else:
    print(Fore.RED + "Invalid choice. Exiting.")
    exit()

# ===================== TIMEOUT =====================

timeout_value = int(input("Enter timeout per host (Recommended: 60-120): "))

# ===================== OUTPUT FILE =====================

output_file = "full_nmap_scan.txt"

total = len(subdomains)

print(Fore.BLUE + f"\n[+] Loaded {total} targets")
print(Fore.BLUE + "[+] Starting Sequential Scan\n")

with open(output_file, "a") as out_file:

    for subdomain in tqdm(subdomains, desc="Scanning Targets", colour="green"):

        print(Fore.YELLOW + f"\n[+] Target → {subdomain}")

        # ⭐ FIXED COMMAND (IMPORTANT)
        command = f"nmap -Pn {scan_flag} {subdomain}"

        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=timeout_value
            )

            out_file.write(f"\n========== SCAN OF {subdomain} ==========\n")
            out_file.write(result.stdout)
            out_file.write("\n\n")

            print(Fore.GREEN + "[✓] Scan Completed")

        except subprocess.TimeoutExpired:

            print(Fore.RED + "[!] Scan Timed Out")

            out_file.write(f"\n========== SCAN OF {subdomain} ==========\n")
            out_file.write("Scan timed out.\n\n")

print(Fore.CYAN + "\n[+] Recon Scan Finished. Results saved in full_nmap_scan.txt\n")