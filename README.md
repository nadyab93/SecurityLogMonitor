# Security Log Monitoring Project

## About This Project
This project is a simple Python script that checks log files for suspicious activity.  
It looks for failed login attempts and attempts to access restricted areas such as an admin page.

The goal of this project is to demonstrate **basic security monitoring and threat detection**, which are important skills for information security and security analyst roles.

---

## What This Script Does
- Reads a log file (`sample_log.txt`)
- Detects **failed login attempts**
- Detects **admin panel access attempts**
- Displays security alerts in the terminal
- Runs using lightweight Python code (Python 3.14)

---

## Tools Used
- Python 3.14  
- Regular Expressions (`re` library)

---

## Getting Started
- Clone this repo: git clone <your-repo-url>
- Go to the project folder: cd SecurityLogMonitor
- Make sure `sample_log.txt` is in the same folder as `log_monitor.py`
- Run the script: python log_monitor.py
- View security alerts directly in the terminal

=== Security Log Monitor ===

ALERT: Failed login detected -> 2026-01-20 10:06:10 - LOGIN FAILURE - user: guest
ALERT: Failed login detected -> 2026-01-20 10:07:15 - LOGIN FAILURE - user: guest
ALERT: Admin panel access attempt -> 2026-01-20 10:10:00 - ACCESS ATTEMPT - /adminpanel - IP: 192.168.1.55

---

## Screenshots

### Script Running
![Script Running](screenshots/script-run.png.png)

### Failed Login Detection
![Failed Login Alert](screenshots/failed-login.png.png)

### Admin Panel Access Detection
![Admin Panel Alert](screenshots/admin-panel.png.png)

---

## Possible Improvements
- Add real-time log monitoring
- Send alerts through email or notifications
- Expand detection to include SQL injection or other attack patterns

---

## License
This project is licensed under the MIT License.
