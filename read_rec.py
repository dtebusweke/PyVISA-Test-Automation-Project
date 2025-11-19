# -*- coding: utf-8 -*-
"""
Created on Tue Jan 14 12:14:51 2025

@author: Nassima/Elias Obreque
elias.sepulveda@northumbria.ac.uk
"""

import numpy as np
import pandas as pd
import pyvisa 
import csv
import datetime
import time

RESOURCE = "USB0::0x0483::0x5740::MP7510C38823658::INSTR"
OUTPUT_CSV = f"sband {time.time()}.csv"
print(OUTPUT_CSV)


    
rm = pyvisa.ResourceManager()
device = rm.open_resource(RESOURCE)
device.read_termination = "\n"
device.write_termination = "\n"
device.write(":INSTrument:SELEct CH1")


print("Device ID:", device.query("*IDN?"))
print("Current Chanel: ", device.query(":INSTrument:SELEct?"))
with open(OUTPUT_CSV, "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Channel", "Voltage", "Current", "Power"])
    start_time = time.time()
    while True:
        try:
            data = device.query(":MEASure:ALL?").strip()
            channel = device.query(":INSTrument:SELEct?")
            print(time.time() - start_time, data.split(","))
            vol, cur, power = data.split(",")
            writer.writerow([time.time() - start_time, channel.strip(), vol, cur, power])
            time.sleep(0.1)
        except KeyboardInterrupt:
            print("Interruption")
            break
device.close()
rm.close()
    

    
