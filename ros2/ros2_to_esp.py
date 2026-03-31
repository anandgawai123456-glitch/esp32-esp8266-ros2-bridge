import socket

ESP8266_IP = "192.168.117.195"   # ← PUT YOUR ESP8266 IP
PORT = 90

while True:
    cmd = input("Enter command (HI IM ANAND IVE BUILD THIS PROJECT/ISNT IT COOL!/ITS LIKE BRIDGE USING 2 ESP/ ESP8266 AND 32): ")

    try:
        s = socket.socket()
        s.connect((ESP8266_IP, PORT))
        s.send((cmd + "\n").encode())
        s.close()

        print("Sent:", cmd)

    except Exception as e:
        print("Error:", e)

