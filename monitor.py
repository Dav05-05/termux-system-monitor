import psutil
import time
import os

def clear_screen():
    os.system('clear')

def main():
    print("--- Termux System Monitor (Safe Mode) ---")
    try:
        while True:
            # We don't clear screen immediately so we can see errors if they happen
            
            # 1. CPU Usage - This is the likely culprit
            try:
                cpu = f"{psutil.cpu_percent(interval=1)}%"
            except PermissionError:
                cpu = "Locked by Android"
            
            # 2. RAM Usage - Usually allowed
            try:
                ram = psutil.virtual_memory()
                ram_stat = f"{ram.percent}% ({ram.used // 10**6}MB / {ram.total // 10**6}MB)"
            except PermissionError:
                ram_stat = "Locked by Android"
            
            # 3. Battery - Usually allowed
            try:
                batt = psutil.sensors_battery()
                batt_stat = f"{batt.percent}%" if batt else "N/A"
            except:
                batt_stat = "N/A"

            clear_screen()
            print("--- Termux System Monitor ---")
            print(f"CPU Usage:    {cpu}")
            print(f"RAM Usage:    {ram_stat}")
            print(f"Battery:      {batt_stat}")
            print("-" * 30)
            print("Note: Some stats are restricted")
            print("by Android's security policy.")
            print("Press Ctrl+C to stop")
            
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitor stopped.")

if __name__ == "__main__":
    main()
