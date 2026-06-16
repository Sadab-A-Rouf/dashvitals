import time
import sys
import psutil
import socketio

# Initialize the network socket client
sio = socketio.Client()

# Configuration
DEVICE_ID = "main-system"
SERVER_URL = "http://localhost:3000"  # Local test server address


@sio.event
def connect():
    print("🚀 Connected to dashvitals server core.")
    # Tell the server who we are right after connecting
    sio.emit('register_device', {'device_id': DEVICE_ID, 'role': 'daemon'})


@sio.event
def disconnect():
    print("❌ Disconnected from dashvitals server.")


def stream_vitals():
    print(f"⚡ Live streaming metrics for '{DEVICE_ID}'...")
    while True:
        if sio.connected:
            try:
                cpu_load = psutil.cpu_percent(interval=None)
                memory = psutil.virtual_memory()
                
                # Format the numbers cleanly into a payload
                payload = {
                    "device_id": DEVICE_ID,
                    "cpu": cpu_load,
                    "ram": {
                        "used": round(memory.used / 1073741824, 2),
                        "total": round(memory.total / 1073741824, 2),
                        "pct": memory.percent
                    }
                }
                
                # Send data over the live pipeline
                sio.emit('metrics_payload', payload)
                
            except Exception as e:
                print(f"Error reading vitals: {e}")
                
        # Send data every 500 milliseconds
        time.sleep(0.5)


def main():
    while True:
        if not sio.connected:
            try:
                print(f"Connecting to backend at {SERVER_URL}...")
                sio.connect(SERVER_URL, wait_timeout=5)
                stream_vitals()
            except socketio.exceptions.ConnectionError:
                print("Server not found. Retrying in 5 seconds...")
                time.sleep(5)
            except KeyboardInterrupt:
                print("\nDaemon closed manually.")
                if sio.connected:
                    sio.disconnect()
                sys.exit(0)


if __name__ == "__main__":
    main()