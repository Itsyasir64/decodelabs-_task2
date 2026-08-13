"""
Rule-Based AI Chatbot - Project 1
DecodeLabs Industrial Training Kit
A simple chatbot using control flow and if-else logic
"""

def main():
    print("=" * 60)
    print("Welcome to DecodeLabs AI Chatbot 🤖")
    print("=" * 60)
    print("\nHello! I'm your AI assistant. Type 'exit' or 'quit' to end our chat.\n")
    
    while True:
        # Get user input
        user_input = input("You: ").strip().lower()
        
        # Exit commands
        if user_input in ['exit', 'quit', 'bye', 'goodbye']:
            print("\nBot: Thank you for chatting with me! Goodbye! 👋\n")
            break
        
        # Empty input handling
        if not user_input:
            print("Bot: Please say something!\n")
            continue
        
        # Greetings
        if user_input in ['hello', 'hi', 'hey', 'greetings']:
            print("Bot: Hello! Nice to meet you! How can I help you today? 😊\n")
        
        elif user_input in ['how are you', 'how are you?', 'how r u']:
            print("Bot: I'm doing great, thanks for asking! I'm ready to assist you. 🙂\n")
        
        elif user_input in ['what is your name', 'who are you', 'your name']:
            print("Bot: I'm DecodeLabs AI Chatbot, your intelligent assistant! 🤖\n")
        
        # Help commands
        elif user_input in ['help', 'help me', 'what can you do']:
            print("Bot: I can help you with:")
            print("  • Answering greetings")
            print("  • Discussing AI and technology")
            print("  • Providing information")
            print("  • Having friendly conversations\n")
        
        # Question handling
        elif user_input.endswith('?'):
            if 'ai' in user_input or 'artificial intelligence' in user_input:
                print("Bot: AI (Artificial Intelligence) is fascinating! It's about creating machines that can think and learn. Would you like to know more? 🧠\n")
            elif 'python' in user_input:
                print("Bot: Python is an excellent programming language for AI and automation! 🐍\n")
            elif 'project' in user_input:
                print("Bot: Project 1 is all about building rule-based chatbots like me! This foundational project teaches you control flow and decision-making logic. 📚\n")
            elif 'decodelabs' in user_input:
                print("Bot: DecodeLabs is an amazing place to learn AI and software development! Check out www.decodelabs.tech 🌐\n")
            else:
                print("Bot: That's an interesting question! I'm still learning, so I might not have all the answers yet. Can you tell me more? 🤔\n")
        
        # Appreciation
        elif user_input in ['thanks', 'thank you', 'thanks!', 'thank you!']:
            print("Bot: You're welcome! Happy to help! 😄\n")
        
        # Project-related queries
        elif 'project 1' in user_input or 'chatbot' in user_input:
            print("Bot: Project 1 is about building a rule-based AI Chatbot using if-else logic. This is the foundation for all AI learning! Keep practicing! 🚀\n")
        
        elif 'decodelabs' in user_input:
            print("Bot: DecodeLabs is a great platform for learning AI engineering! 📍 Greater Lucknow, India. You can reach them at decodelabs.tech@gmail.com\n")
        
        # Default response for unknown inputs
        else:
            print("Bot: That's interesting! I'm still learning about that. Can you rephrase or tell me more? 💭\n")

if __name__ == "__main__":
    main()
