import os
import sys
import time
import webbrowser

# ANSI Colors for Termux
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
CYAN = '\033[96m'
WHITE = '\033[97m'
RESET = '\033[0m'
BOLD = '\033[1m'

def clear_screen():
    os.system('clear')

def banner():
    # SANA BOSS ASCII Art in RED
    print(RED + BOLD)
    print(r"""
  __  __    _    _  _______   ______   __
 |  \/  |  / \  | |/ / ____| |  _ \ \ / /
 | |\/| | / _ \ | ' /|  _|   | |_) \ V / 
 | |  | |/ ___ \| . \| |___  |  _ < | |  
 |_|  |_/_/   \_\_|\_\_____| |_| \_\|_|  
                                         
  ____    _    _   _    _      ____   ___  ____ ____  
 / ___|  / \  | \ | |  / \    | __ ) / _ \/ ___/ ___| 
 \___ \ / _ \ |  \| | / _ \   |  _ \| | | \___ \___ \ 
  ___) / ___ \| |\  |/ ___ \  | |_) | |_| |___) |__) |
 |____/_/   \_\_| \_/_/   \_\ |____/ \___/|____/____/ 
    """ + RESET)
    print(CYAN + "="*50 + RESET)

def draw_yellow_border_input():
    print("\n" * 2)
    text = " choose any number "
    width = len(text) + 2
    print(YELLOW + BOLD + "   " + "╔" + "═"*width + "╗")
    print("   " + "║" + text + "║")
    print("   " + "╚" + "═"*width + "╝" + RESET)
    
    try:
        choice = input(YELLOW + "   ╰──> " + RESET)
        return choice
    except KeyboardInterrupt:
        sys.exit()

def draw_blue_border_uid():
    print("\n" * 2)
    text = " enter your game uid "
    width = len(text) + 2
    print(BLUE + BOLD + "   " + "╔" + "═"*width + "╗")
    print("   " + "║" + text + "║")
    print("   " + "╚" + "═"*width + "╝" + RESET)
    
    uid = input(BLUE + "   ╰──> " + RESET)
    return uid

def animation_hack(package_name):
    clear_screen()
    # 30-40 seconds animation
    # Text moving upwards simulation
    duration = 35  # seconds
    start_time = time.time()
    
    line_count = 0
    while (time.time() - start_time) < duration:
        # Simple effect: printing lines creates upward scroll
        # We print only the package name as requested
        print(GREEN + f"Injecting... {package_name} ... Success {line_count}%" + RESET)
        time.sleep(0.1) # Fast speed
        line_count += 1
        if line_count > 100:
            line_count = 1
            
    clear_screen()
    print("\n" * 5)
    print(GREEN + BOLD + f" [SUCCESS] {package_name} has been successfully added to your account!" + RESET)
    print(WHITE + " (It may take up to 24 hours to reflect)" + RESET)
    print("\n" * 3)
    
    while True:
        cmd = input(RED + "Type 'exit' to quit: " + RESET)
        if cmd.lower() == 'exit':
            sys.exit()

def main_menu():
    while True:
        clear_screen()
        banner()
        
        # Menu Options
        print(GREEN + " [01] Unlimited Diamond Hack")
        print(" [02] Skin Hack")
        print(" [03] Garena Gift Center")
        print(" [04] Redeem code Hack")
        print(" [05] Any problem contact me")  # Changed
        print(" [06] Any problem contact me") # Changed
        print(RED + " [07] Exit" + RESET)
        
        choice = draw_yellow_border_input()
        
        if choice == '1':
            process_hack("Unlimited Diamond Hack")
        elif choice == '2':
            process_hack("Skin Hack")
        elif choice == '3':
            process_hack("Garena Gift Center")
        elif choice == '4':
            process_hack("Redeem code Hack")
        elif choice == '5':
            handle_whatsapp()
        elif choice == '6':
            process_hack("Contact Request Sent") 
        elif choice == '7':
            sys.exit()
        else:
            # Invalid input logic (Does nothing as per 'wont work' request, just reloads)
            continue

def handle_whatsapp():
    msg = """Let's chat on WhatsApp! It's a fast, simple, and secure app we can use to message and call each other for free. Get it at https://whatsapp.com/dl/"""
    print("\n" + WHITE + msg + RESET)
    
    # Try to open link
    url = "https://whatsapp.com/dl/"
    try:
        # This works on many terminals, specific logic for Termux below
        os.system(f"termux-open-url {url}")
    except:
        # Fallback for PC or if termux-open-url fails
        webbrowser.open(url)
    
    input(YELLOW + "\nPress Enter to return..." + RESET)

def process_hack(pkg_name):
    clear_screen()
    banner()
    
    # Draw blue border for UID
    uid = draw_blue_border_uid()
    
    if uid:
        animation_hack(pkg_name)

if __name__ == "__main__":
    main_menu()