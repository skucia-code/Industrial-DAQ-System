# 🚀 Real-Time Industrial Telemetry System

## 🛠️ Technical Overview
A robust Data Acquisition (DAQ) system integrating an **Arduino Uno** microcontroller with a high-performance **Python** monitoring application. The project implements a complete signal processing pipeline: from analog sensor sampling and edge-side data scaling to real-time visualization and historical data archiving on a PC.

### Key Functionalities:
* **Firmware (C++/Arduino):**
    * High-stability sampling using a non-blocking event loop (`millis()`).
    * Local Human-Machine Interface (HMI) support via I2C LCD display.
* **Communication:**
    * Reliable data transmission via UART bus (9600 bps).
    * Optimized CSV-formatted data framing for efficient parsing.
* **Dashboard (Python):**
    * Dynamic live data visualization using the `Matplotlib` library.
    * Automated data logging module for long-term storage in `.csv` format.
    * Post-session graphical report generation (`.png`).

## 📦 Getting Started
1. Connect the hardware (Arduino Uno + Potentiometer + I2C LCD).
2. Upload the control firmware located in `src/sensor_control.ino` to your Arduino.
3. Install the required Python dependencies:
   ```bash
   pip install pyserial matplotlib

   ## 🔌 Connection Diagram
![Wiring Diagram](docs/wiring_diagram.png)