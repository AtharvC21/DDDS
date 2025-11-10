"""
Enhanced Log Viewer for Driver Monitoring System
Displays detailed event logs with color coding and analysis
"""

import os
from datetime import datetime
from colorama import init, Fore, Back, Style

# Initialize colorama for Windows color support
try:
    init(autoreset=True)
    COLOR_SUPPORT = True
except:
    COLOR_SUPPORT = False

def print_colored(text, color=None):
    """Print with color if supported"""
    if COLOR_SUPPORT and color:
        print(color + text + Style.RESET_ALL)
    else:
        print(text)

def parse_log_line(line):
    """Parse log line and extract information"""
    try:
        parts = line.split(" - ")
        if len(parts) >= 3:
            timestamp = parts[0]
            level = parts[1]
            message = " - ".join(parts[2:])
            return timestamp, level, message
        return None, None, line
    except:
        return None, None, line

def categorize_event(message):
    """Categorize event type"""
    message_lower = message.lower()
    if "drowsiness" in message_lower:
        return "DROWSY", Fore.RED
    elif "yawn" in message_lower:
        return "YAWN", Fore.YELLOW
    elif "head pose" in message_lower or "head down" in message_lower or "head tilt" in message_lower:
        return "HEAD", Fore.CYAN
    elif "session started" in message_lower:
        return "START", Fore.GREEN
    elif "session ended" in message_lower:
        return "END", Fore.GREEN
    elif "calibrat" in message_lower:
        return "CALIB", Fore.MAGENTA
    else:
        return "INFO", Fore.WHITE

def view_logs(num_lines=50, filter_type=None):
    """
    View detailed logs with formatting
    
    Args:
        num_lines: Number of recent lines to show (default 50, 0 for all)
        filter_type: Filter by event type ('DROWSY', 'YAWN', 'HEAD', None for all)
    """
    log_file = "logs/events.log"
    
    if not os.path.exists(log_file):
        print_colored("❌ No log file found at: logs/events.log", Fore.RED)
        return
    
    print_colored("\n" + "="*100, Fore.CYAN)
    print_colored("DRIVER MONITORING SYSTEM - DETAILED EVENT LOGS", Fore.CYAN + Style.BRIGHT)
    print_colored("="*100 + "\n", Fore.CYAN)
    
    # Read log file
    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    if not lines:
        print_colored("No log entries found.", Fore.YELLOW)
        return
    
    # Get recent lines
    if num_lines > 0:
        lines = lines[-num_lines:]
    
    # Statistics
    stats = {
        'DROWSY': 0,
        'YAWN': 0,
        'HEAD': 0,
        'SESSIONS': 0
    }
    
    # Display logs
    print_colored(f"Showing {len(lines)} log entries:\n", Fore.WHITE)
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        timestamp, level, message = parse_log_line(line)
        event_type, color = categorize_event(message)
        
        # Count statistics
        if event_type in stats:
            stats[event_type] += 1
        if "session started" in message.lower():
            stats['SESSIONS'] += 1
        
        # Filter if requested
        if filter_type and event_type != filter_type:
            continue
        
        # Format output
        if level == "WARNING":
            icon = "⚠️"
        elif level == "ERROR":
            icon = "❌"
        elif "session" in message.lower():
            icon = "📋"
        else:
            icon = "ℹ️"
        
        # Print with appropriate color
        if COLOR_SUPPORT:
            if level == "WARNING":
                print(f"{Fore.YELLOW}{icon} [{timestamp}] {Style.BRIGHT}{message}{Style.RESET_ALL}")
            elif level == "ERROR":
                print(f"{Fore.RED}{icon} [{timestamp}] {Style.BRIGHT}{message}{Style.RESET_ALL}")
            elif "=" in message:
                print(f"{Fore.CYAN}{message}{Style.RESET_ALL}")
            else:
                print(f"{color}{icon} [{timestamp}] {message}{Style.RESET_ALL}")
        else:
            print(f"{icon} [{timestamp}] {message}")
    
    # Display summary
    print_colored("\n" + "="*100, Fore.CYAN)
    print_colored("SESSION STATISTICS", Fore.CYAN + Style.BRIGHT)
    print_colored("="*100, Fore.CYAN)
    
    print(f"\n📊 Total Events:")
    print_colored(f"   🚨 Drowsiness Alerts: {stats['DROWSY']}", Fore.RED)
    print_colored(f"   😮 Yawning Events: {stats['YAWN']}", Fore.YELLOW)
    print_colored(f"   👤 Head Pose Alerts: {stats['HEAD']}", Fore.CYAN)
    print_colored(f"   📋 Sessions Recorded: {stats['SESSIONS']}", Fore.GREEN)
    
    total_alerts = stats['DROWSY'] + stats['YAWN'] + stats['HEAD']
    print(f"\n   📈 Total Fatigue Alerts: {total_alerts}")
    
    if total_alerts > 0:
        print(f"\n💡 Alert Distribution:")
        print(f"   Drowsiness: {stats['DROWSY']/total_alerts*100:.1f}%")
        print(f"   Yawning: {stats['YAWN']/total_alerts*100:.1f}%")
        print(f"   Head Pose: {stats['HEAD']/total_alerts*100:.1f}%")
    
    print_colored("\n" + "="*100 + "\n", Fore.CYAN)

def view_latest_session():
    """View only the most recent session"""
    log_file = "logs/events.log"
    
    if not os.path.exists(log_file):
        print_colored("❌ No log file found", Fore.RED)
        return
    
    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Find last session start
    session_start_idx = -1
    for i in range(len(lines)-1, -1, -1):
        if "NEW DETECTION SESSION STARTED" in lines[i]:
            session_start_idx = i
            break
    
    if session_start_idx == -1:
        print_colored("No complete session found", Fore.YELLOW)
        return
    
    # Display from session start
    print_colored("\n" + "="*100, Fore.GREEN)
    print_colored("LATEST SESSION DETAILS", Fore.GREEN + Style.BRIGHT)
    print_colored("="*100 + "\n", Fore.GREEN)
    
    for line in lines[session_start_idx:]:
        line = line.strip()
        if not line:
            continue
        
        timestamp, level, message = parse_log_line(line)
        event_type, color = categorize_event(message)
        
        if COLOR_SUPPORT:
            if level == "WARNING":
                print(f"{Fore.YELLOW}⚠️  {message}{Style.RESET_ALL}")
            elif "=" in message:
                print(f"{Fore.CYAN}{message}{Style.RESET_ALL}")
            else:
                print(f"{color}{message}{Style.RESET_ALL}")
        else:
            print(message)
    
    print()

def main():
    """Main menu for log viewer"""
    while True:
        print_colored("\n" + "="*60, Fore.CYAN)
        print_colored("DRIVER MONITORING SYSTEM - LOG VIEWER", Fore.CYAN + Style.BRIGHT)
        print_colored("="*60, Fore.CYAN)
        
        print("\nSelect an option:")
        print("  1. View last 50 log entries")
        print("  2. View all logs")
        print("  3. View latest session only")
        print("  4. Filter: Drowsiness alerts only")
        print("  5. Filter: Yawning events only")
        print("  6. Filter: Head pose alerts only")
        print("  7. Open log file in notepad")
        print("  0. Exit")
        
        choice = input("\nEnter choice (0-7): ").strip()
        
        if choice == "1":
            view_logs(50)
        elif choice == "2":
            view_logs(0)
        elif choice == "3":
            view_latest_session()
        elif choice == "4":
            view_logs(0, "DROWSY")
        elif choice == "5":
            view_logs(0, "YAWN")
        elif choice == "6":
            view_logs(0, "HEAD")
        elif choice == "7":
            try:
                os.startfile("logs/events.log")
                print_colored("✓ Opened in default editor", Fore.GREEN)
            except:
                print_colored("❌ Could not open file", Fore.RED)
        elif choice == "0":
            print_colored("\nGoodbye! Drive safely! 🚗", Fore.GREEN)
            break
        else:
            print_colored("Invalid choice. Try again.", Fore.RED)
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    # Install colorama if needed
    try:
        import colorama
    except ImportError:
        print("Installing colorama for better display...")
        os.system("pip install colorama")
        from colorama import init, Fore, Back, Style
        init(autoreset=True)
    
    main()