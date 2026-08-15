# Rule-Based AI Chatbot - Project 1
# DecodeLabs Industrial Training Kit

# Knowledge base: dictionary mapping user intents to bot responses
responses = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! What can I do for you?",
    "how are you": "I'm just a program, but I'm running smoothly! How about you?",
    "what is your name": "I am RuleBot, a simple rule-based chatbot.",
    "help": "I can respond to greetings, tell you my name, and chat a little. Try saying 'hello' or 'bye'!",
    "who made you": "I was built as part of the DecodeLabs AI Internship, Project 1.",
    "thank you": "You're welcome!",
    "thanks": "Anytime! Happy to help.",
}

# Exit commands that will break the loop
exit_commands = {"bye", "exit", "quit", "goodbye"}

def get_response(user_input: str) -> str:
    """Look up the cleaned user input in the responses dictionary."""
    return responses.get(user_input, "I do not understand. Could you rephrase that?")

def chatbot():
    print("RuleBot: Hello! I'm your rule-based assistant. Type 'bye' to exit.")
    
    while True:  # continuous loop (the "heartbeat")
        raw_input_text = input("You: ")
        
        # Phase 1: Sanitization & Normalization
        clean_input = raw_input_text.lower().strip()
        
        # Exit condition (Kill Command)
        if clean_input in exit_commands:
            print("RuleBot: Goodbye! Have a great day.")
            break
        
        # Phase 2: Process - dictionary lookup with fallback
        reply = get_response(clean_input)
        
        # Phase 3: Output
        print(f"RuleBot: {reply}")

if __name__ == "__main__":
    chatbot()