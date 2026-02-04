import random
import os
import csv
from datetime import datetime
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

# Twilio credentials
ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_NUMBER = os.getenv("TWILIO_NUMBER")
TARGET_NUMBER = os.getenv("TARGET_NUMBER")
THRESHOLD = float(os.getenv("THRESHOLD", 45))

client = Client(ACCOUNT_SID, AUTH_TOKEN)

DATA_FILE = "data_log.csv"

# Create CSV header if not exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "temperature", "status"])

def get_sensor_data():
    """Simulate temperature sensor"""
    return random.uniform(20, 60)

def make_call(temp):
    """Trigger Twilio call"""
    call = client.calls.create(
        to=TARGET_NUMBER,
        from_=TWILIO_NUMBER,
        twiml=f'<Response><Say>Alert! Temperature reached {int(temp)} degrees. Please check immediately.</Say></Response>'
    )
    return call.sid

def log_data(temp, status):
    """Save reading to CSV file"""
    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), f"{temp:.2f}", status])

def check_sensor_and_call():
    temp = get_sensor_data()
    print(f"Current Temperature: {temp:.2f}")

    if temp > THRESHOLD:
        sid = make_call(temp)
        status = f"High ({temp:.2f}°C) — Call Triggered (SID: {sid})"
    else:
        status = f"Normal ({temp:.2f}°C)"

    log_data(temp, status)
    return status

def get_recent_data(limit=10):
    """Return last N readings for the chart"""
    data = []
    try:
        with open(DATA_FILE, "r") as f:
            reader = list(csv.DictReader(f))
            data = reader[-limit:]
    except FileNotFoundError:
        pass
    return data
