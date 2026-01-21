# log_monitor.py

import re

# Path to the log file
log_file = "sample_log.txt"

# Define suspicious patterns
failed_login_pattern = r"LOGIN FAILURE"
admin_access_pattern = r"/adminpanel"

# Read log file
with open(log_file, "r") as file:
    logs = file.readlines()

print("=== Security Log Monitor ===\n")
alerts = []

for line in logs:
    if re.search(failed_login_pattern, line):
        alerts.append(f"ALERT: Failed login detected -> {line.strip()}")
    if re.search(admin_access_pattern, line):
        alerts.append(f"ALERT: Admin panel access attempt -> {line.strip()}")

# Print alerts
if alerts:
    for alert in alerts:
        print(alert)
else:
    print("No suspicious activity detected.")
