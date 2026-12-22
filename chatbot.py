responses = {
    "hello": "Hi, how are you?",
    "help": "How can I help you?",
    "thank you": "You're welcome anything else I can help with?",
    "bye": "Bye, I hope you have a great day!"
}

while True:
    message = input("You: ").lower()
    matched = True

    for keyword in responses:
        if keyword in message:
            print("AI Bot:", responses[keyword])
            matched = True
            break

    if not matched:
        print("AI Bot: I'm not sure how to respond to that.")

    if "bye" in message:
        break