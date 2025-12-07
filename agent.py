import ollama
from listen import listen
from speak import speak

with open("event_prompt.txt", "r") as f:
    event_prompt = f.read()

print("🎙️ Voice Agent Ready (offline)")
print("Bolna start karo...")

while True:
    user_text = listen()
    if user_text.lower() in ["exit", "quit", "bye"]:
        speak("Goodbye!")
        break

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": event_prompt},
            {"role": "user", "content": user_text}
        ]
    )

    bot = response["message"]["content"]
    print("Agent:", bot)
    speak(bot)
