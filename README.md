# Azan Pi Lite (Prayer Dashboard)

## Overview
A lightweight, modern Islamic prayer times dashboard designed specifically for low-resource hardware, particularly the originial Raspberry Pi 1. This project operates as a standalone Kiosk display, showing prayer times, local weather, and a Dhikr ticker, all highly optimized for performance and minimal memory footprint.

## Local API Key (Do Not Commit)
This project can optionally use Google Gemini to generate Dhikr / short reminders.

- The API key must live in a local file named `config.js`.
- `config.js` is **ignored by git** (see `.gitignore`) and should never be committed or shared.
- To set it up: copy `config.example.js` → `config.js`, then edit `GEMINI_API_KEY`.

## Hardware Specifications & Constraints

### 1. Display (Screen)
- **Resolution:** 800x480 pixels (WVGA).
- **Type:** Typically used with 5-inch or 7-inch LCD displays dedicated to Raspberry Pi.
- **Design Approach:** The CSS layout is strictly constrained to these dimensions. This ensures no scrollbars appear, providing a clean, edge-to-edge, tablet-like experience tailored for an Azan dashboard.

### 2. Microcontroller (Raspberry Pi 1)
Due to constraints encountered with heavy libraries like PyQt5 or WebEngine on this specific board model, the project acknowledges the following hardware realities:
- **CPU:** Single-Core 700 MHz (legacy ARMv6 architecture).
- **RAM:** Limited to 256MB - 512MB.
- **Architecture Limitations:** The ARMv6 architecture does not efficiently support modern, heavy web browsers or advanced frameworks like Electron and QtWebEngine. 
- **Resource Consumption:** While the device consumes very little power, it suffers severe software bottlenecks ("chokes") if tasked with running complex runtime environments (like a full Chromium browser wrapped inside Python).

## Technical Recommendations & Optimizations

To ensure smooth operation on such legacy hardware, the project implements the following strategies:

- **Lightweight Design:** The front-end utilizes a "Flat" design paradigm. We completely avoid heavy background images, utilizing CSS native Gradients instead, which consume zero RAM.
- **Execution Strategy:** We run the dashboard in fullscreen using a lightweight WebView (`pywebview`) to avoid heavy browsers on very low-resource hardware.
- **Asynchronous Data Refresh:** The frontend JavaScript is meticulously configured to update prayer times and weather dynamically (via AJAX requests). This eliminates the need for full-page reloads, preserving device stability and ensuring continuous, uninterrupted display.

## Remote Execution & Kiosk Management

To interact with the Raspberry Pi remotely (for example, to stop or start the dashboard), you must use **SSH** rather than just a file mount (SFTP).

### 1. Connect via SSH
Open your terminal and connect to the Raspberry Pi using its IP address:
```bash
ssh ahmedpi1@10.42.0.11
```
*(You will be prompted for the Pi's password)*

### 2. Navigate to the Project Folder
Once inside the SSH session, go to the project folder:
```bash
cd /home/ahmedpi1/Desktop/Azan
```

Make sure `pywebview` system dependencies are installed on the Raspberry Pi:
```bash
sudo apt install python3-webview gir1.2-webkit2-4.0
```

### 3. Managing the Dashboard
**To stop the currently running dashboard:**
If the dashboard is already running and you need to close it to apply updates:
```bash
sudo pkill -f start_dashboard.py
```

**To start the dashboard on the physical screen:**
Because you are running the command remotely via SSH, you must tell the Raspberry Pi to open the graphical window on its main connected screen (the 5"/7" LCD). We do this using `DISPLAY=:0`:
```bash
DISPLAY=:0 python3 start_dashboard.py
```
