import serial
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import csv
import time
import os

# --- CONFIGURATION ---
SERIAL_PORT = 'COM6'  # Ensure this matches your Arduino port!
BAUD_RATE = 9600
LOG_FILE = "sensor_data_log.csv"

# Serial Port Initialization
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # Wait for connection to stabilize
    print(f"Successfully connected to {SERIAL_PORT}")
except Exception as e:
    print(f"ERROR: Could not open serial port: {e}")
    exit()

# Data and CSV File Preparation
x_data, y_data = [], []
file_exists = os.path.isfile(LOG_FILE)
csv_file = open(LOG_FILE, "a", newline="")
writer = csv.writer(csv_file)

# Write header if file is new
if not file_exists:
    writer.writerow(["Timestamp", "RawValue", "Percentage"])

# Plot Configuration
fig, ax = plt.subplots()
line_plot, = ax.plot([], [], color='green', label='System Load [%]')
ax.set_ylim(0, 105)
ax.set_title("Real-Time Data Acquisition System")
ax.set_xlabel("Samples")
ax.set_ylabel("Value [%]")
ax.grid(True)
ax.legend()

def update(frame):
    if ser.in_waiting > 0:
        try:
            line = ser.readline().decode('utf-8').strip()
            if "," in line:
                raw, percent = line.split(",")
                val = int(percent)
                timestamp = time.strftime("%H:%M:%S")

                # Data Archiving (Logging)
                writer.writerow([timestamp, raw, val])
                csv_file.flush()

                # Update Plot Data
                y_data.append(val)
                x_data.append(len(y_data))
                
                # Show only last 50 points for better readability
                line_plot.set_data(x_data[-50:], y_data[-50:])
                ax.set_xlim(max(0, len(y_data)-50), len(y_data)+5)
                
        except Exception as e:
            print(f"Data processing error: {e}")
    return line_plot,

# --- Resource Cleanup and Report Generation ---

def generate_report():
    print("\nGenerating final report...")
    
    # Create a new hidden figure for the report
    fig_rep, ax_rep = plt.subplots(figsize=(10, 6))
    
    if y_data:
        # Plot all captured session data
        ax_rep.plot(x_data, y_data, color='blue', linewidth=1, label='Session Data [%]')
        ax_rep.set_ylim(0, 105)
        ax_rep.set_title(f"Final Session Report - {time.strftime('%Y-%m-%d %H:%M:%S')}")
        ax_rep.set_xlabel("Sample Number")
        ax_rep.set_ylabel("Value [%]")
        ax_rep.grid(True)
        ax_rep.legend()
        
        # Save the report as a high-quality PNG
        fig_rep.savefig("final_report.png", dpi=100)
        print("Graphical report successfully saved as final_report.png")
    else:
        print("Error: No data available to generate report.")
    
    plt.close(fig_rep)

def on_close_event(event):
    print("\nMonitoring window closed by user.")
    
    # Securely close serial port and file
    if ser.is_open:
        ser.close()
    if not csv_file.closed:
        csv_file.close()

# Connect the close event to the cleanup function
fig.canvas.mpl_connect('close_event', on_close_event)

try:
    ani = FuncAnimation(fig, update, interval=100, cache_frame_data=False)
    plt.tight_layout()
    plt.show()
except KeyboardInterrupt:
    print("\nManual interruption by user.")
finally:
    # Final cleanup ensuring resources are released
    if ser.is_open:
        ser.close()
    if not csv_file.closed:
        csv_file.close()
        
    # Generate visual summary after closing the main window
    generate_report()