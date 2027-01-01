# ADB Pocket Tool

A lightweight, zero-dependency Python CLI wrapper for common ADB tasks when testing, modding, or troubleshooting Android devices.

## Features
- List connected ADB devices with details
- Quick device & battery info lookup (`getprop` + `dumpsys battery`)
- Toggle system-wide immersive mode (`policy_control`)
- Capture and pull screenshots directly to your computer
- One-step reboot to system, bootloader, or recovery

## Requirements
- Python 3.8+
- Android Platform Tools (`adb`) installed and added to your `PATH`
- USB debugging enabled on your Android device

## Usage
```bash
git clone [https://github.com/](https://github.com/)<your-username>/adb-pocket-tool.git
cd adb-pocket-tool
python3 adb_tool.py
