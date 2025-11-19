📌 Overview
This script communicates with a USB-connected instrument (likely a power supply or a measuring device) using the PyVISA library. It continuously logs voltage, current, and power readings into a CSV file until interrupted.

🔹 Step-by-Step Explanation
1️⃣ Import Required Libraries
import numpy as np
import pandas as pd
import pyvisa
import csv
import datetime
import time

1. numpy & pandas: Not used directly here, but they are commonly used for numerical and tabular data processing.
2. pyvisa: A library for communicating with test instruments (e.g., oscilloscopes, power supplies, multimeters).
3. csv: For writing measurement data to a CSV file.
4. datetime: Used for generating a timestamped filename.
5. time: Used for time tracking and delays.

2️⃣ Define Instrument Resource & Output CSV
RESOURCE = "USB0::0x0483::0x5740::MP7510C38823658::INSTR"
OUTPUT_CSV = f"sband_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
print(f"Saving data to: {OUTPUT_CSV}")

1. RESOURCE: This is the unique identifier for the connected instrument.
2. OUTPUT_CSV: A filename that includes the current date and time (e.g., sband_20250215_141530.csv).
3. print(...): Displays the filename for reference.

3️⃣ Connect to the Instrument
rm = pyvisa.ResourceManager()
device = rm.open_resource(RESOURCE)
device.read_termination = "\n"  # Ensures proper message termination

1. pyvisa.ResourceManager(): Initializes VISA communication.
2. rm.open_resource(RESOURCE): Connects to the instrument.
3. device.read_termination = "\n": Ensures commands sent to the device are properly terminated.

4️⃣ Select Measurement Channel
device.write(":INSTrument:SELEct CH1")

1. This command tells the instrument to use Channel 1 (CH1) for measurements.

5️⃣ Query Device Information
print("Device ID:", device.query("*IDN?"))
print("Current Channel:", device.query(":INSTrument:SELEct?"))

1. device.query("*IDN?"): Asks the instrument for its identification (e.g., manufacturer, model).
2. device.query(":INSTrument:SELEct?"): Confirms which channel is currently selected.

6️⃣ Open a CSV File for Logging
with open(OUTPUT_CSV, "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Channel", "Voltage", "Current", "Power"])

1. Opens a new CSV file (w = write mode).
2. csv.writer(file): Creates a CSV writer object.
3. writer.writerow([...]): Writes the header row.

7️⃣ Start Data Collection
start_time = time.time()
try:
    while True:
        ...
1. start_time = time.time(): Records the start time to track elapsed time.
2. while True: Starts an infinite loop to continuously collect data.

8️⃣ Read Measurements from the Instrument
data = device.query(":MEASure:ALL?").strip()
channel = device.query(":INSTrument:SELEct?").strip()

1. device.query(":MEASure:ALL?"): Asks the instrument to return voltage, current, and power.
2. strip(): Removes any leading/trailing whitespace.
3. device.query(":INSTrument:SELEct?"): Retrieves the active measurement channel.

9️⃣ Ensure Data is Correctly Formatted
values = data.split(",")
if len(values) == 3:
    vol, cur, power = values

1. data.split(","): Splits the response into a list (e.g., ["5.0", "1.2", "6.0"]).
2. Validation Check: Ensures exactly 3 values are received (avoiding crashes).

🔟 Write Data to CSV and Print to Console
elapsed_time = round(time.time() - start_time, 3)
print(elapsed_time, [vol, cur, power])

writer.writerow([elapsed_time, channel, vol, cur, power])

1. elapsed_time: Computes how long the script has been running.
2. print(...): Displays readings in the console.
3. writer.writerow([...]): Saves the measurement in the CSV file.

1️⃣1️⃣ Pause Before Next Reading
time.sleep(0.1)

1. Pauses for 0.1 seconds (100ms) before the next measurement to prevent flooding the device with requests.

1️⃣2️⃣ Handle Keyboard Interrupt (Exit Gracefully)
except KeyboardInterrupt:
    print("\nInterruption detected. Stopping data logging.")

1. When the user presses Ctrl + C, the script:
2. Stops the loop.
3. Prints "Interruption detected. Stopping data logging.".

1️⃣3️⃣ Close Device Connection
device.close()
rm.close()
print("Device connection closed.")

1. Closes communication with the instrument to free up system resources.

🔥 Final Summary
🚀 What This Script Does
Connects to a USB instrument (power meter, oscilloscope, etc.).
Selects Channel 1 for measurement.
Retrieves the device ID and confirms the selected channel.
Opens a CSV file to log data.
Starts an infinite loop:
Reads voltage, current, and power.
Logs data in the CSV file.
Prints readings in real time.
Waits 0.1 seconds before the next measurement.
Stops safely when interrupted (Ctrl + C).
Closes the connection to the instrument.
