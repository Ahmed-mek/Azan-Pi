# Azan Pi Lite (Prayer Dashboard)

## Overview
A lightweight, modern Islamic prayer times dashboard designed specifically for low-resource hardware, particularly the originial Raspberry Pi 1. This project operates as a standalone Kiosk display, showing prayer times, local weather, and a Dhikr ticker, all highly optimized for performance and minimal memory footprint.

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
- **Execution Strategy:** The ideal execution method is running a lightweight, native browser (e.g., `luakit`) in **Kiosk Mode**. Using python wrappers to embed a browser consumes a massive chunk of the limited ~512MB RAM, which we avoid.
- **Asynchronous Data Refresh:** The frontend JavaScript is meticulously configured to update prayer times and weather dynamically (via AJAX requests). This eliminates the need for full-page reloads, preserving device stability and ensuring continuous, uninterrupted display.
