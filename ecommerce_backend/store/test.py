import sys
import os
import django
from dotenv import load_dotenv

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ecommerce_backend.settings")  # ← replace with your actual settings module
django.setup()


from langchain_bot import ChatBotAgent

# Load environment variables
load_dotenv()


def test_chatbot():
    try:
        # Initialize the ChatBotAgent
        bot = ChatBotAgent()
        
        # Define the test query
        query = "Recommend me a dress for a casual movie night"
        
        # Run the ProductSearch tool
        results = bot.search_tool.func(query)
        
        # Print the results
        print("Search Results:")
        print(results)
        
        # Optionally, test the full agent response
        agent_response = bot.run(query)
        print("\nAgent Response:")
        print(agent_response)
        
    except Exception as e:
        print(f"Error during test: {e}")

if __name__ == "__main__":
    test_chatbot()