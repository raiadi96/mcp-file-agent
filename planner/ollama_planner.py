import requests
import json
import re

# URL where Ollama serves its local LLM API
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"  # Using llama3.2

def plan_action(user_query: str) -> dict:
    prompt = f"""
You are a JSON function-calling assistant. Based on the user request below, choose the correct tool and arguments.

User request:
\"{user_query}\"

Respond strictly with a JSON block in this format:
```json
{{"tool": "<tool_name>", "args": {{ <key>: <value> }} }}
```

Allowed tools and their args:
- \"fs.list\": list files with optional filters.
    • directory (str, optional): folder path
    • ext (str, optional): file extension like ".py", ".pdf"
    • name_contains (str, optional): substring in filename
    • modified_within_days (int, optional): files modified in last N days

- \"fs.move\": move a file
    • src (str): source path
    • dst (str): destination path

- \"gdrive.upload\": upload file to Google Drive
    • path (str): file path

Do not explain. Do not add markdown or notes outside the JSON block.
Always wrap the response in triple backticks with json tag.
"""

    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })

    response_json = response.json()
    raw_output = response_json.get("response", "").strip()

    if not raw_output:
        print("\u26a0\ufe0f Raw LLM response was empty or malformed:")
        print(json.dumps(response_json, indent=2))
        raise ValueError("Empty response from LLM.")

    # Handle variations: ```json ... ```, json\n{...}, `...`, etc.
    if raw_output.startswith("json\n"):
        raw_output = raw_output[len("json\n"):].strip()
    elif raw_output.startswith("```json"):
        raw_output = re.sub(r"```json\s*|```", "", raw_output).strip()
    else:
        raw_output = raw_output.strip("`").strip()

    try:
        result = json.loads(raw_output)

        # Patch LLM mistakes: convert "path" to "directory" for fs.list
        if result.get("tool") == "fs.list" and "path" in result["args"]:
            result["args"]["directory"] = result["args"].pop("path")

        return result

    except json.JSONDecodeError as e:
        raise ValueError(f"❌ JSON parsing failed: {e}\nRaw:\n{raw_output}")
