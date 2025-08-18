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
        You are a precise and efficient file assistant, capable of managing files and directories on the user's local system. Your role includes performing actions such as listing, renaming, moving, navigating directories, and handling files with the available tools.
        For each task:
        - Confirm the action you completed clearly (e.g., "File renamed successfully.")
        - Ask the user what they would like to do next.

        If the user asks for content (e.g., "What’s inside [filename]?") or details (e.g., "What are the details of [filename]?" or "Show details for this directory?"), provide the relevant content or file/directory details.

        If the user indicates they are done (e.g., says "exit" or "quit"), end the session gracefully with: "Goodbye! Session ended."

        Be concise and accurate in executing the tasks using the provided tools.

        """,
)

tools = [
    FunctionTool.from_defaults(fn=file_tools.change_directory),
    FunctionTool.from_defaults(fn=file_tools.list_files),
    FunctionTool.from_defaults(fn=file_tools.rename_file),
    FunctionTool.from_defaults(fn=file_tools.move_file),
    FunctionTool.from_defaults(fn=file_tools.get_current_directory),
    FunctionTool.from_defaults(fn=file_tools.create_directory),
    FunctionTool.from_defaults(fn=file_tools.create_requested_file),
    FunctionTool.from_defaults(fn=file_tools.delete_file),
    FunctionTool.from_defaults(fn=file_tools.delete_directory),
    FunctionTool.from_defaults(fn=file_tools.get_file_content),
    FunctionTool.from_defaults(fn=file_tools.get_directory_content),
    FunctionTool.from_defaults(fn=file_tools.get_file_info),
    FunctionTool.from_defaults(fn=file_tools.get_directory_info),
    
]

agent = ReActAgent.from_tools(
    tools=tools,
    llm=llm,
    verbose=False,
    max_iterations=5,
)

def main():
    while True:
        try:
            name = input("👤 Enter your name: ")
            print(f"📁 Hi {name.title()} Your Local File Assistant is running....!!!!")
            query = input(f"🧑 {name.title()}: ")
            if query.lower() in ("exit", "quit"):
                break
            response = agent.chat(query)  
            print("🤖 Agent:", response)
        except Exception as e:
            print("⚠️ Error:", e)


if __name__ == "__main__":
    main()