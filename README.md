# ESP32 - ESP8266 ROS2 Bridge 🤖

## 🚀 Overview
This project demonstrates a ROS2-inspired communication system using ESP8266 and ESP32 over WiFi.

## 🧠 Architecture
ROS2 (Laptop) → ESP8266 (Bridge) → ESP32 (Receiver)

## 📡 Features
- WiFi-based communication
- Publisher-Subscriber model
- Command control system (F, L, R, S)

## 📂 Project Structure
- `esp8266/` → Bridge code
- `esp32/` → Receiver code
- `ros2/` → Laptop communication script

## ⚙️ How It Works
1. Laptop sends command (Python/ROS2)
2. ESP8266 receives and forwards
3. ESP32 processes command

## 🔧 Example Commands
- F → Forward
- L → Left
- R → Right
- S → Stop

## 🎯 Output Example
ESP32:
Received: F  
Action: Forward  

## 🔥 Future Improvements
- Motor control
- Sensor feedback
- Full ROS2 integration

## 👨‍💻 Author
Anand Pradeep Gawai
