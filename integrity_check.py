import hashlib
import time
import os

# পর্যবেক্ষণযোগ্য ফাইলের নাম
FILE_TO_WATCH = 'index.html'
# লগ ফাইলের নাম
LOG_FILE = 'audit_log.txt'

def calculate_hash(filename):
    sha256_hash = hashlib.sha256()
    with open(filename, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def log_event(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{time.ctime()}: {message}\n")

print(f"Monitoring {FILE_TO_WATCH} started...")
last_hash = calculate_hash(FILE_TO_WATCH)

try:
    while True:
        time.sleep(10)  # প্রতি ১০ সেকেন্ড পরপর চেক করবে
        current_hash = calculate_hash(FILE_TO_WATCH)
        
        if current_hash != last_hash:
            msg = f"ALERT: Integrity violation detected! New Hash: {current_hash}"
            print(msg)
            log_event(msg)
            last_hash = current_hash
        else:
            print("System Integrity: OK")
except KeyboardInterrupt:
    print("Monitoring stopped.")

