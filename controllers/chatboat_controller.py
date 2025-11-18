"""
Chat controller: handles chatbot responses and saves history.
"""

from  models. chatbot_model import save_chat
import random

def get_bot_response(message):
    message = message.lower()
    if "fever" in message:
        return "You might have a viral infection. Stay hydrated and rest. Consult a doctor if it persists."
    elif "headache" in message:
        return "Try drinking water and resting. If it's severe or frequent, consult a neurologist."
    elif "cold" in message:
        return "Use steam inhalation and warm fluids. If symptoms worsen, seek medical advice."
    else:
        return random.choice([
            "Can you describe your symptoms more clearly?",
            "I'm here to help. What are you feeling?",
            "Let me know your symptoms so I can assist."
        ])

def process_chat(user_id, message):
    response = get_bot_response(message)
    save_chat(user_id, message, response)
    return response
