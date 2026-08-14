def chatbot():
    print("AI Business Assistant")
    print("Type 'bye' to exit.\n")

    responses = {
        "hello": "Hello! How can I help you today?",
        "hi": "Hi! Welcome. How can I assist you?",
        "services": "We provide AI chatbot development, Python automation, and customer-support solutions.",
        "price": "Our pricing depends on the features and complexity of the chatbot.",
        "contact": "Please leave your contact details and we will get back to you.",
        "help": "I can answer questions about our services, pricing, and support."
    }

    while True:
        user_message = input("You: ").lower().strip()

        if user_message == "bye":
            print("Bot: Thank you for chatting. Goodbye!")
            break

        response = responses.get(
            user_message,
            "Bot: I'm not sure I understand. Please ask about our services, pricing, contact, or help."
        )

        if user_message in responses:
            print("Bot:", response)
        else:
            print(response)


if __name__ == "__main__":
    chatbot()
