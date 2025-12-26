🐍 Python Multi-Client Chat Application

A simple real-time chat application built using Python socket programming and multithreading, allowing multiple clients (even from different systems on the same network) to communicate through a central server.

📌 Features

✅ Real-time messaging

✅ Supports multiple clients

✅ Client–Server architecture

✅ Username-based chat

✅ TCP socket programming

✅ Multithreading for concurrency

✅ Works on multiple systems (LAN)

🛠 Tech Stack
Layer	Technology
Language	Python 3.x
Networking	TCP Sockets
Concurrency	Threading
OS Support	Windows, macOS, Linux

No external libraries required — uses only Python built-in modules.

📁 Project Structure
chat-app/
│
├── server.py   # Chat server
└── client.py   # Chat client

⚙️ Prerequisites

Python 3.x installed

Check Python version:

python --version


or

python3 --version

🚀 How to Run (Same System)
1️⃣ Start the Server
python server.py


Output:

✅ Server is running...

2️⃣ Start Client (New Terminal)
python client.py


Enter username when prompted.

3️⃣ Start Multiple Clients

Open multiple terminals and run:

python client.py

🌐 Run on Multiple Systems (LAN)
🔹 Server (server.py)
HOST = "0.0.0.0"   # Accept connections from any system
PORT = 5555

🔹 Client (client.py)
HOST = "SERVER_IP_ADDRESS"  # Example: 192.168.1.5
PORT = 5555


✔ All systems must be connected to the same Wi-Fi / LAN

📸 Sample Output
Server
📡 Connected with ('192.168.1.12', 50321)
👤 Username: Varun

Client
✅ Varun joined the chat!
Varun: Hello everyone!

🧠 Concepts Used

TCP Socket Programming

Client–Server Model

Multithreading

Message Broadcasting

Network Communication

⭐ Optional Enhancements

💾 Save chat history to file

🔐 Encrypted communication

👤 Private messaging

🖼 GUI using Tkinter

🌍 Internet-based chat

📚 Use Cases

Computer Networks Mini Project

Python Practice Project

GitHub Portfolio

Interview Demonstration

📄 License

This project is open-source and free to use for learning and educational purposes.

🙌 Author

Varun
ISE Engineering Student
Python | Networking | Backend Development

⭐ If you like this project, don’t forget to star the repository!
