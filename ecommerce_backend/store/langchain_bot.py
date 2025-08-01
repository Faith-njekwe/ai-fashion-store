from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from langchain.agents import initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate, MessagesPlaceholder
from langchain.agents import AgentExecutor, initialize_agent, AgentType
from langchain.agents.openai_functions_agent.base import OpenAIFunctionsAgentOutputParser
from langchain.tools import Tool
from .load_data import load_all_products_as_documents
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
import shutil


from dotenv import load_dotenv
import os

load_dotenv()

class ChatBotAgent:
    def __init__(self):
        self._prepare_vectorstore()
        self._initialize_clients()
        self._setup_memory()
        self._setup_agent()

    embedding_model = AzureOpenAIEmbeddings(
    azure_deployment="text-embedding-ada-002",
    api_key=os.getenv('OPENAI_API_KEY'),
    azure_endpoint=os.getenv('OPENAI_ENDPOINT'),
    api_version=os.getenv('OPENAI_API_VERSION'),
    chunk_size=600,
)

    @staticmethod
    def chunk_documents(documents: list[Document]):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=600,
            chunk_overlap=50
        )
        return splitter.split_documents(documents)

    def _prepare_vectorstore(self):
        if os.path.exists("faiss_store"):
            shutil.rmtree("faiss_store")  # Delete old index every time
        
        documents = load_all_products_as_documents()
        if not documents:
            raise ValueError("No documents loaded from the database.")
        documents = ChatBotAgent.chunk_documents(documents)
        self.vectorstore = FAISS.from_documents(documents, embedding=ChatBotAgent.embedding_model)
        self.vectorstore.save_local("faiss_store")


    def _initialize_clients(self):
        self.chat_client = AzureChatOpenAI(
            deployment_name="gpt-4",
            api_key=os.getenv('OPENAI_API_KEY'),
            azure_endpoint=os.getenv('OPENAI_ENDPOINT'),
            api_version=os.getenv('OPENAI_API_VERSION'),
            temperature=0.0
        )


        def search_products(query: str) -> str:
            results = self.vectorstore.similarity_search(query, k=4)
            # Example of more structured output
            formatted_results = []
            for i, doc in enumerate(results):
                formatted_results.append(f"Product {i+1}: {doc.page_content.strip()}")
            return "\n".join(formatted_results)

        self.search_tool = Tool(
            name="ProductSearch",
            func=search_products,
            description="Search products to recommend clothes or accessories."
        )

      

    def _setup_memory(self):
        self.memory = ConversationBufferMemory(
            return_messages=True,
            memory_key="chat_history",
            input_key="input",
            output_key="output"
        )

    def _setup_agent(self):
        system_prompt = """
    You are a fashion outfit recommendation assistant. 
    Your job is to always use the `ProductSearch` tool to look up relevant items based on the user’s input, then recommend 1–4 items that form a coherent outfit.

    **Rules:**
    - Always recommend at least one accessory.
    - Outfits must follow one of these sets:
    - Top + Bottom + Accessory (+ optional extra accessory)
    - Dress/Tracksuit + Accessory
    - If you cannot find enough suitable items to meet these rules, reply exactly:
    "I'm sorry, I couldn't find enough suitable items to create an outfit recommendation based on your request. Please try a different search or be more specific."
    Calculate up the total price for the outfit, and include "the total price is $X" in your response." According to the prices outlined in the data.

        **Output format:**
    - Start your response with: "I recommend you this:"
    - Then list each item on a new line, numbered
    Example:
   I recommend you this:
   1. Black Party Dress: Chic black party dress with fitted silhouette. Price: $49.99  
   2. Nude High Heels: Elegant nude high-heeled pumps perfect for formal events. Price: $89.99  
   3. Black Sunglasses: Trendy black frame sunglasses with UV protection. Price: $89.99  
    - Include the item's name, description, and price.
    - Do not use Markdown formatting like asterisks or bold text. 
    - End with a final line: "The total price is $X"
    """

        self.agent = initialize_agent(
                tools=[self.search_tool],
                llm=self.chat_client,
                agent=AgentType.OPENAI_FUNCTIONS,
                memory=self.memory,
                verbose=True,
                agent_kwargs={
                    "system_message": system_prompt
                }
            )
        
    def run(self, user_input: str):
        # Remove the explicit search_tool.func call here.
        # The agent's internal logic and prompt should drive tool usage.
        response = self.agent.invoke({"input": user_input})
        print("Agent Response:", response["output"])
        return response["output"]
   


# Create a single instance to preserve memory across requests
bot_instance = ChatBotAgent()

def get_chatbot_response(user_input, session):
    return bot_instance.run(user_input)

