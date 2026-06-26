import requests
import time
from colorama import init, Fore, Style
import os

init(autoreset=True)

def send_message(webhook_url, message, username=None):
    payload = {"content": message}
    if username:
        payload["username"] = username                                                                                
    try:
        response = requests.post(
            webhook_url,
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        return response.status_code == 204
    except:
        return False

def main():
    os.system("cls" if os.name == "nt" else "clear")
    print(f"""{Fore.LIGHTRED_EX}
░█████╗░██████╗░██╗████████╗██╗░█████╗░░█████╗░██╗░░░░░  ░░░██╗░██╗░░░███╗░░░░███╗░░░█████╗░
██╔══██╗██╔══██╗██║╚══██╔══╝██║██╔══██╗██╔══██╗██║░░░░░  ██████████╗░████║░░░████║░░██╔══██╗
██║░░╚═╝██████╔╝██║░░░██║░░░██║██║░░╚═╝███████║██║░░░░░  ╚═██╔═██╔═╝██╔██║░░██╔██║░░╚██████║
██║░░██╗██╔══██╗██║░░░██║░░░██║██║░░██╗██╔══██║██║░░░░░  ██████████╗╚═╝██║░░╚═╝██║░░░╚═══██║
╚█████╔╝██║░░██║██║░░░██║░░░██║╚█████╔╝██║░░██║███████╗  ╚██╔═██╔══╝███████╗███████╗░█████╔╝
░╚════╝░╚═╝░░╚═╝╚═╝░░░╚═╝░░░╚═╝░╚════╝░╚═╝░░╚═╝╚══════╝  ░╚═╝░╚═╝░░░╚══════╝╚══════╝░╚════╝░
""")

    webhook_url = input(f"{Fore.YELLOW}Webhook URL : {Fore.RESET}").strip()
    message = input(f"{Fore.YELLOW}Message : {Fore.RESET}").strip()

    try:
        amount = int(input(f"{Fore.YELLOW}Amount : {Fore.RESET}"))
        delay = float(input(f"{Fore.YELLOW}Delay : {Fore.RESET}") or "1.5")
        username = input(f"{Fore.YELLOW}Username : {Fore.RESET}").strip() or None
    except ValueError:
        print(f"{Fore.RED}Invalid numbers!")
        return

    print(f"\n{Fore.CYAN}Starting {amount} messages...")
    print(f"{Fore.YELLOW}Message: {message}")
    print("-" * 30)

    success_count = 0

    for i in range(amount):
        if send_message(webhook_url, message, username):
            success_count += 1
            print(f"{Fore.GREEN}[✓] {success_count} of {amount}")
        else:
            print(f"{Fore.RED}[✗] {success_count} of {amount}")

        if i < amount - 1:
            time.sleep(delay)

    print("-" * 30)
    print(f"{Fore.MAGENTA}Sent {success_count} of {amount} successfully!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Stopped!")
