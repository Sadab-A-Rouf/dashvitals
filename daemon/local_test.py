import time
import psutil

print("--- Testing Hardware Vitals Subsystem ---")

try:
    # Gather physical and logical metrics
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    
    total_gb = round(memory.total / (1024 ** 3), 2)
    available_gb = round(memory.available / (1024 ** 3), 2)
    
    print(f"Processor Load: {cpu_usage}%")
    print(f"Memory Matrix:  {available_gb} GB free out of {total_gb} GB")
    print("---------------------------------------")
    print("Status: Core readings successful.")

except Exception as e:
    print(f"Hardware Access Error: {e}")