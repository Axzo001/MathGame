import sys
from .main import main_menu
from .engine.display import Colors, fast_print, clear_screen

def main():
    try:
        main_menu()
    except KeyboardInterrupt:
        clear_screen()
        fast_print(f"\n  {Colors.YELLOW}Game terminated by user (KeyboardInterrupt). Goodbye!{Colors.RESET}")
        sys.exit(0)

if __name__ == '__main__':
    main()
