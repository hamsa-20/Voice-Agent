# Voice Agent – Order Status Assistant

This project demonstrates a simple voice-based assistant that allows customers
to check the status of their orders by interacting with an automated agent.

The assistant uses an AI-generated voice to respond to the user, retrieves order
information from a mock database, and applies basic business logic based on the
order status.

If an order is marked as delayed, the system automatically generates and
communicates a discount code to the customer to improve the experience.

---

## Features
- Voice-based responses using ElevenLabs Text-to-Speech
- Fetches order status from a mock JSON database
- Dynamically generates a discount code for delayed orders
- Simple and clear voice-to-logic workflow

---

## Tech Stack
- Python
- FastAPI
- ElevenLabs Text-to-Speech API

---

## How It Works
1. A user requests the order status by providing an order ID.
2. The system retrieves the order details from a JSON file.
3. The voice agent responds with the order status.
4. If the order is delayed, a discount code is generated and spoken to the user.

---

## Project Structure
```bash
Voice-Agent/
│
├── server/
│ ├── app.py
│ ├── orders.json
│ ├── offers.py
│ └── requirements.txt
│
├── demo/
│ ├── voice-interaction.mp4
│ └── workflow.png
│
└── README.md
```
---


---

## Demo
- A screen recording demonstrating the voice interaction is included.
- A workflow diagram illustrating the logic flow is also provided.

---

## Notes
This project focuses on demonstrating voice integration and backend logic.
No frontend interface is required, as the primary interaction is through voice output.
