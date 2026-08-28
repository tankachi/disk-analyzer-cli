import os
import sys
import subprocess

REQUIRED_PACKAGES = ["colorama", "pyfiglet", "psutil"]

def auto_install_requirements():
    for package in REQUIRED_PACKAGES:
        try:
            __import__(package)
        except ImportError:
            print(f"[+] Installation automatique de : {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

auto_install_requirements()

import pyfiglet
from colorama import init, Fore, Style
import psutil

init(autoreset=True)

RAINBOW_COLORS = [
    Fore.RED, Fore.LIGHTRED_EX, Fore.YELLOW, Fore.LIGHTYELLOW_EX,
    Fore.GREEN, Fore.LIGHTGREEN_EX, Fore.CYAN, Fore.LIGHTCYAN_EX,
    Fore.BLUE, Fore.LIGHTBLUE_EX, Fore.MAGENTA, Fore.LIGHTMAGENTA_EX
]

def make_rainbow_text(text):
    colored_result = ""
    color_index = 0
    for char in text:
        if char in ["\n", "\r", " "]:
            colored_result += char
        else:
            colored_result += Style.BRIGHT + RAINBOW_COLORS[color_index % len(RAINBOW_COLORS)] + char
            color_index += 1
    return colored_result + Style.RESET_ALL

def print_banner():
    figlet_text = pyfiglet.figlet_format("TANKACHI", font="standard")
    print(Fore.RED + Style.BRIGHT + "==========================================================================")
    print(make_rainbow_text(figlet_text), end="")
    print(Fore.RED + Style.BRIGHT + "                 [ DISK SPACE ANALYZER CLI ]")
    print(Fore.RED + Style.BRIGHT + "                         BY TANKACHI")
    print(Fore.RED + Style.BRIGHT + "==========================================================================" + Style.RESET_ALL)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_size_format(b):
    for unit in ['o', 'Ko', 'Mo', 'Go', 'To']:
        if b < 1024.0:
            return f"{b:.2f} {unit}"
        b /= 1024.0
    return f"{b:.2f} Po"

def analyze_disks():
    print(Fore.YELLOW + "\n📊 ANALYSE DES DISQUES ET PARTITIONS DU PC :\n")
    partitions = psutil.disk_partitions(all=False)
    
    disk_data = []
    for partition in partitions:
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            disk_data.append({
                "device": partition.device,
                "total": usage.total,
                "used": usage.used,
                "free": usage.free,
                "percent": usage.percent
            })
        except PermissionError:
            continue

    print(Fore.WHITE + "=" * 75)
    for d in disk_data:
        total_str = get_size_format(d['total'])
        used_str = get_size_format(d['used'])
        free_str = get_size_format(d['free'])
        
        color = Fore.GREEN if d['percent'] < 80 else (Fore.YELLOW if d['percent'] < 90 else Fore.RED)
        
        print(Fore.CYAN + f" 💽 Lecteur : {Style.BRIGHT}{d['device']}{Style.RESET_ALL}")
        print(f"    ├─ Total   : {total_str}")
        print(f"    ├─ Utilisé : {used_str} ({color}{d['percent']}%{Style.RESET_ALL})")
        print(f"    └─ Libre   : {free_str}")
        print("-" * 75)
    
    # Option de sauvegarde d'un rapport propre
    save = input(Fore.GREEN + "\nVeux-tu exporter ce rapport dans un dossier 'reports' ? (o/n) : ").strip().lower()
    if save == 'o':
        try:
            output_dir = "reports"
            os.makedirs(output_dir, exist_ok=True)
            file_path = os.path.join(output_dir, "disk_report.txt")

            with open(file_path, "w", encoding="utf-8") as f:
                f.write("=== RAPPORT D'ESPACE DISQUE - TANKACHI ===\n\n")
                for d in disk_data:
                    f.write(f"Lecteur: {d['device']} | Total: {get_size_format(d['total'])} | Utilisé: {get_size_format(d['used'])} ({d['percent']}%) | Libre: {get_size_format(d['free'])}\n")
            
            abs_path = os.path.abspath(file_path)
            print(Fore.GREEN + f" [✔] Rapport exporté avec succès : {abs_path}")
        except Exception as e:
            print(Fore.RED + f" [!] Erreur : {str(e)}")

def main():
    clear_screen()
    print_banner()

    while True:
        analyze_disks()
        
        choice = input(Fore.YELLOW + "\nVoulez-vous rafraîchir l'analyse ? (o/n) : ").strip().lower()
        if choice != 'o':
            break
        clear_screen()
        print_banner()

    print(Fore.GREEN + "\nMerci d'avoir utilisé Disk Analyzer par TANKACHI !")
    input(Fore.YELLOW + "\nAppuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()