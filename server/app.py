import json
import os
from fastapi import FastAPI
from elevenlabs.client import ElevenLabs
from offers import generate_discount_code

client = ElevenLabs(
    api_key="sk_763f0dabfccb0372be2bb857eeab818340cc2aa0eb108fda"
)

app = FastAPI()

def speak(message: str):
    audio_stream = client.text_to_speech.convert(
        voice_id="21m00Tcm4TlvDq8ikWAM",  # Rachel
        model_id="eleven_turbo_v2",      # FREE-TIER MODEL
        text=message
    )

    audio_file = "response.mp3"
    with open(audio_file, "wb") as f:
        for chunk in audio_stream:
            f.write(chunk)

    os.startfile(audio_file)  # Windows-safe


@app.get("/order-status/{order_id}")
def get_order_status(order_id: str):
    with open("orders.json") as f:
        orders = json.load(f)

    if order_id not in orders:
        speak("Sorry, I could not find your order.")
        return {"error": "Order not found"}

    status = orders[order_id]["status"]

    if status.lower() == "delayed":
        discount = generate_discount_code()
        speak(
            "Your order is currently delayed. "
            "We apologize for the inconvenience. "
            f"Here is a five dollar discount code: {discount}"
        )
        return {
            "order_id": order_id,
            "status": status,
            "discount_code": discount
        }

    speak(f"Your order status is {status}. Thank you for calling.")
    return {
        "order_id": order_id,
        "status": status
    }
