import datetime

print("=== Secure Login Monitor ===")

warning_count = 0

# blocked devices
blocked_devices = ["pc", "laptop", "desktop", "computer"]

# allowed smartphone brands
smartphones = [
    "redmi","realme","vivo","oppo","iphone","oneplus",
    "samsung","nokia","motorola","iqoo","pixel","poco"
]

while True:

    user_device = input("\nEnter device name: ").lower()

    # ===== TIME CHECK =====
    login_time = datetime.datetime.now().hour

    if login_time < 6 or login_time > 23:
        print("⚠ Suspicious login time detected!")
        warning_count += 1


    # ===== DEVICE CHECK =====
    if any(word in user_device for word in blocked_devices):
        print("❌ PC devices are NOT allowed!")
        status = "Blocked Device"
        warning_count += 1

    elif any(phone in user_device for phone in smartphones):
        print("✅ Smartphone detected — Login Safe")
        status = "Safe Login"

    else:
        print("⚠ Unknown device detected")
        status = "Unknown Device"
        warning_count += 1


    # ===== LOG SAVE =====
    with open("login_log.txt","a") as file:
        file.write(f"{datetime.datetime.now()} | {user_device} | {status}\n")


    # ===== ALERT SYSTEM =====
    print("Warnings:", warning_count)

    if warning_count >= 5:
        print("\n🚨 TOO MANY WARNINGS — SYSTEM LOCKED!")
        break