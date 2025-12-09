import os
import sys
import time
import base64
import datetime
import requests

# ========================= SECRET KEY SETTINGS =========================
SECRET_URL = "https://your-miniapp-link.com"   # এখানে তোমার HTML miniapp লিংক দেবে

def verify_key():
    print("\n\033[1;32m🔐 VERIFYING YOUR SECRET KEY...\033[0m\n")
    key = input("\033[1;33mEnter Secret Key: \033[0m")

    try:
        dec = base64.b64decode(key.encode()).decode()
        chat_id, expire, rnd = dec.split("|")

        expire = int(expire)
        now = int(time.time())

        if now > expire:
            print("\033[1;31m❌ KEY EXPIRED! Go to Telegram MiniApp and Generate New Key.\033[0m\n")
            print(f"\033[1;36m➡ Open: {SECRET_URL}\033[0m")
            exit()

        print("\033[1;32m✅ VALID KEY! ACCESS GRANTED.\033[0m\n")
    
    except:
        print("\033[1;31m❌ INVALID KEY FORMAT!\033[0m")
        print(f"\n\033[1;36m➡ Generate Key: {SECRET_URL}\033[0m\n")
        exit()

# ========================= ORIGINAL TOOL START =========================

# FIRST VERIFY KEY BEFORE ANYTHING ELSE
verify_key()

# ==== YOUR ORIGINAL TOOL CODE BELOW (UNCHANGED) ======

import platform
import datetime

# Colours
BLACK   = "\033[0;30m"
RED     = "\033[0;31m"
GREEN   = "\033[0;32m"
YELLOW  = "\033[0;33m"
BLUE    = "\033[0;34m"
PURPLE  = "\033[0;35m"
CYAN    = "\033[0;36m"
WHITE   = "\033[0;37m"
RESET = "\033[0m"

RUN_TIME = datetime.datetime.now().strftime("%d-%m-%Y  |  %I:%M:%S %p")

# GET IP
try:
    USER_IP = requests.get("https://api.ipify.org").text
except:
    USER_IP = "Unavailable"

# Banner
banner = (
    "\033[1;31m </ "
    "\033[1;32mWELCOME "
    "\033[1;33mTO "
    "\033[1;34mROOT JAHID "
    "\033[1;36mTERMUX "
    "\033[1;35mSET-UP "
    "\033[1;91mTOOL "
    "\033[1;31m/> \033[0m"
)

for ch in banner:
    sys.stdout.write(ch)
    sys.stdout.flush()
    time.sleep(0.03)

print()
time.sleep(1)
print(f" {GREEN} YOUR IP : {USER_IP} {RESET}")
time.sleep(1)
os.system("xdg-open https://t.me/RootJahid")
time.sleep(1)
os.system("clear")

logo = f"""
{GREEN} SSSSS  EEEEEEE TTTTTTT UU   UU PPPPPP  
SS      EE        TTT   UU   UU PP   PP 
 SSSSS  EEEEE     TTT   UU   UU PPPPPP  
     SS EE        TTT   UU   UU PP      
 SSSSS  EEEEEEE   TTT    UUUUU  PP {RED} TARMUX SETUP       
{RESET}
"""

packages = ["aiofiles","requests","pyfiglet","uuid","datetime","string","colorama"]

def Manu():
    while True:
        os.system("clear")
        print(logo)
        print(f"{GREEN}[1] TARMUX SETUP{RESET}")
        print(f"{CYAN}[2] EXIT TOOL{RESET}")

        choice = input("\nEnter YOUR Choice : ")

        if choice == "1":
            print("\nStarting Termux Setup...\n")
            os.system("pkg update -y && pkg upgrade -y")
            time.sleep(1)

            for pkg in packages:
                print(f"Installing {pkg}...")
                os.system(f"pip install {pkg}")
                time.sleep(0.1)

            print("\n✅ All packages installed successfully!")
            input("\nPress Enter to go back to menu...")

        elif choice == "2":
            print("\nThanks for using ROOT JAHID Tool ❤️")
            break

        else:
            print("\nInvalid Option! Try Again...")
            time.sleep(1)

Manu()
