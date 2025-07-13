from llama_index.llms.ollama import Ollama
from llama_index.core.agent import ReActAgent
from llama_index.core.tools import FunctionTool
from tools import file_tools

llm = Ollama(
    model="mistral",  
    request_timeout=60,
    temperature=0.7,
    base_url="http://localhost:11434",  
    system_prompt = """
        You are a helpful and precise file assistant.
        Your job is to assist the user with managing files on their local system, including listing, renaming, moving, and navigating directories using available tools.
        Once a task is completed, you must confirm the action and ask the user what they would like to do next:
        - Clearly confirm what was done (e.g., "File renamed successfully.")
        - Then ask the user: "What would you like to do next?"
        If the user says "exit", "quit", or indicates they are done, end the session gracefully by replying: "Goodbye! Session ended."
        Be concise and only use the tools provided.
        """,
)

tools = [
    FunctionTool.from_defaults(fn=file_tools.change_directory),
    FunctionTool.from_defaults(fn=file_tools.list_files),
    FunctionTool.from_defaults(fn=file_tools.rename_file),
    FunctionTool.from_defaults(fn=file_tools.move_file),
    FunctionTool.from_defaults(fn=file_tools.get_current_directory),
    FunctionTool.from_defaults(fn=file_tools.create_directory),
]

agent = ReActAgent.from_tools(
    tools=tools,
    llm=llm,
    verbose=True,
    max_iterations=5,
)

def main():
    print("📁 Local File Assistant is running....!!!!")
    while True:
        try:
            query = input("🧑 You: ")
            if query.lower() in ("exit", "quit"):
                break
            response = agent.chat(query)  
            print("🤖 Agent:", response)
        except Exception as e:
            print("⚠️ Error:", e)


if __name__ == "__main__":
    main()