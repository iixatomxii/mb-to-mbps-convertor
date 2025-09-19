import pyperclip
import msvcrt

def convert_and_copy():
    try:
        mbps = float(input("Enter speed in MBps: "))
        converted = mbps * 8
        result = f"{mbps} MBps = {converted:.2f} mbps"
        pyperclip.copy(result)
        print(result)
        print("✅ Copied to clipboard!")
    except ValueError:
        print("❌ Invalid input. Please enter a numeric value.")

print("=== MBps to mbps Converter ===")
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