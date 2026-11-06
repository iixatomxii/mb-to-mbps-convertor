import pyperclip
import msvcrt

def convert_and_copy():
    try:
        print("\nChoose conversion mode:")
        print("1. MB/s ➝ MBPS")
        print("2. MBPS ➝ MB/s")
        print("3. Both directions")

        choice = input("Enter choice (1/2/3): ").strip()

        if choice == "1":
            mbps = float(input("Enter speed in MBps: "))
            converted = mbps * 8
            result = f"{mbps} MBps = {converted:.2f} Mbps"

        elif choice == "2":
            mbps = float(input("Enter speed in Mbps: "))
            converted = mbps / 8
            result = f"{mbps} Mbps = {converted:.2f} MBps"

        elif choice == "3":
            mbps = float(input("Enter speed in MBps: "))
            converted_mbps = mbps * 8
            converted_MBps = mbps / 8
            result = (
                f"{mbps} MB/ps = {converted_mbps:.2f} Mbps\n"
                f"{mbps} Mbps = {converted_MBps:.2f} MB/ps"
            )
        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")
            return

        pyperclip.copy(result)
        print(result)
        print("✅ Copied to clipboard!")

    except ValueError:
        print("❌ Invalid input. Please enter a numeric value.")

print("=== Speed Converter (MBps ↔ Mbps) ===")
print("Press [Enter] to convert another value, or [Esc] to exit.\n")

while True:
    convert_and_copy()
    print("\nWaiting for key... Press ESC to Close or Press Enter to Enter a New Value")

    while True:
        key = msvcrt.getch()
        if key == b'\x1b':  # ESC key
            print("👋 Exiting...")
            exit()
        elif key == b'\r':  # Enter key
            break