# synapsecraft-ai-core
Core AI systems and intelligent automation tools by SynapseCraft AI
# 🔐 AI Security Login System

An intelligent login monitoring system that detects suspicious device access and alerts users in real time.

---

## 🚀 Features
- Detects unknown devices
- Allows only smartphone logins
- Blocks PC/Laptop access
- Suspicious login alert system
- Login log tracking

---

## 🧠 How It Works
The system checks the device name entered during login and validates whether it matches a supported smartphone brand.  
If not → it flags as suspicious.

---

## 📱 Allowed Devices
- Android phones
- iPhones
- 4G / 5G smartphones

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
python Ai_security.py
```

---

## 📂 Project Structure
```
Ai_security.py → Main program
logs.txt → Login history
```

---

## 🔒 Security Logic
The system uses keyword pattern detection to identify mobile devices and reject unknown hardware types.

---

## 👨‍💻 Author
**Ayan Chowdhury**  
Founder — SynapseCraft AI

---

## 📜 License
MIT License
