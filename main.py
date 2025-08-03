from planner.ollama_planner import plan_action
from tools.fs_tools import list_files, move_file
from tools.gdrive_tool import upload_file

def main():
    print("🧠 MCP File Agent (CLI) is ready. Type your command.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("> ").strip()
        if user_input.lower() in ['exit', 'quit']:
            print("👋 Goodbye.")
            break

        try:
            action = plan_action(user_input)
            print("🧠 Planner output:", action)  # Add this
            tool = action["tool"]
            args = action["args"]

            if tool == "fs.list":
                result = list_files(**args)
            elif tool == "fs.move":
                result = move_file(**args)
            elif tool == "gdrive.upload":
                result = upload_file(**args)
            else:
                result = f"❌ Unknown tool: {tool}"

            print(result)
        except Exception as e:
            print(f"⚠️ Error: {e}")

if __name__ == "__main__":
    main()
