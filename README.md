# Termux System Monitor
A lightweight Python-based system monitor designed to run in the Termux environment on Android.

## Features
- Real-time RAM and Battery tracking.
- Resilience against Android `/proc` permission errors.
- Clean CLI interface.

## Challenges Overcome
On Android 10+, access to `/proc/stat` is restricted. This project uses 
try/except blocks to gracefully handle `PermissionError` while still 
providing available system metrics.
