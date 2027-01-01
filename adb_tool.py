import subprocess
import sys
import datetime


def run_adb(*args):
    cmd = ["adb", *args]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except FileNotFoundError:
        print("Error: 'adb' not found. Make sure Android Platform Tools are in your PATH.")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {' '.join(cmd)}")
        if e.stderr:
            print(e.stderr.strip())
        return None


def device_info():
    print("\n--- Device Info ---")
    props = {
        "Brand": "ro.product.brand",
        "Model": "ro.product.model",
        "Android": "ro.build.version.release",
        "SDK": "ro.build.version.sdk",
        "ABI": "ro.product.cpu.abi",
    }
    for label, prop in props.items():
        val = run_adb("shell", "getprop", prop)
        print(f"{label}: {val or 'Unknown'}")
    battery = run_adb("shell", "dumpsys", "battery")
    if battery:
        for line in battery.splitlines():
            if "level:" in line or "temperature:" in line:
                print(line.strip())


def list_devices():
    print("\n--- Connected Devices ---")
    out = run_adb("devices", "-l")
    print(out or "No devices found.")


def toggle_immersive():
    print("\n1) Full immersive (hide status & nav bars)")
    print("2) Hide nav bar only")
    print("3) Reset to default")
    choice = input("Choose: ").strip()
    mapping = {
        "1": "immersive.full=*",
        "2": "immersive.navigation=*",
        "3": "immersive.off=*",
    }
    if choice in mapping:
        run_adb("shell", "settings", "put", "global", "policy_control", mapping[choice])
        print(f"Applied: {mapping[choice]}")
    else:
        print("Invalid choice.")


def take_screenshot():
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{ts}.png"
    remote = f"/sdcard/{filename}"
    run_adb("shell", "screencap", "-p", remote)
    run_adb("pull", remote, filename)
    run_adb("shell", "rm", remote)
    print(f"Saved screenshot to ./{filename}")


def reboot_menu():
    print("\n1) Reboot system")
    print("2) Reboot bootloader (Fastboot)")
    print("3) Reboot recovery")
    choice = input("Choose: ").strip()
    if choice == "1":
        run_adb("reboot")
    elif choice == "2":
        run_adb("reboot", "bootloader")
    elif choice == "3":
        run_adb("reboot", "recovery")
    else:
        print("Invalid choice.")


def main():
    menu = {
        "1": ("List connected devices", list_devices),
        "2": ("Show device & battery info", device_info),
        "3": ("Toggle immersive mode", toggle_immersive),
        "4": ("Take screenshot to PC", take_screenshot),
        "5": ("Reboot menu (system/bootloader/recovery)", reboot_menu),
    }
    while True:
        print("\n=== ADB Pocket Tool ===")
        for key, (label, _) in menu.items():
            print(f"{key}) {label}")
        print("0) Exit")
        choice = input("\nSelect option: ").strip()
        if choice == "0":
            break
        action = menu.get(choice)
        if action:
            action[1]()
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
