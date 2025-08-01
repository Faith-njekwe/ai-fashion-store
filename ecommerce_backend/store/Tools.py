from langchain.tools import Tool

def search_products(query: str) -> str:
    results = vectorstore.similarity_search(query, k=3)
    # Format results nicely for output
    formatted = "\n".join([doc.page_content for doc in results])
    return formatted

search_tool = Tool(
    name="ProductSearch",
    func=search_products,
    description="Use to find relevant clothes or accessories based on user preferences."
)
