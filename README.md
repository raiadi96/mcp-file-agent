# 🧠 MCP File Agent (CLI)

A lightweight Modular Code Planner (MCP)-based agent that:
- Accepts natural language file-related commands via CLI
- Uses Ollama + LLaMA 3.2 locally for tool planning
- Supports local file operations and Google Drive upload
- Logs all actions into SQLite for traceability

---

## 📦 Features

- 🧠 LLM planner (LLaMA 3.2 via Ollama)
- 🔧 Modular tools: `fs.list`, `fs.move`, `gdrive.upload`
- 🖥️ CLI-based interaction
- 🧹 File filters: extension, name match, modified time
- ☁️ Real Google Drive upload via OAuth
- 🗃️ Logs every interaction to `agent_log.db`

---

## 🛠️ Setup

### 1. Clone + Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

### 2. Install Requirements
```bash
pip install -r requirements.txt
```

### 3. Start Ollama Locally
```bash
ollama run llama3
```

### 4. Google Drive Credentials
- Place `credentials.json` inside `credentials/`
- OAuth flow will run the first time you upload

---

## 🚀 Run the Agent
```bash
python main.py
```

Try:
```
> list all .py files
> move test.txt to backup/test.txt
> upload backup/test.txt to google drive
```

---

## 🗃️ SQLite Logging
- Location: `logs/agent_log.db`
- Table: `interactions`
- Columns: timestamp, user_input, tool, args, result

---

## 📂 Directory Structure
```
mcp-file-agent/
├── main.py
├── planner/
│   └── ollama_planner.py
├── tools/
│   ├── fs_tool.py
│   └── gdrive_tool.py
├── logs/
│   └── logger.py
├── credentials/
│   └── credentials.json
├── requirements.txt
├── README.md
```

---

## ✅ Coming Soon
- Vector memory for searchable context
- Tool plugin system
- Agent history recall via CLI

---

## 📘 License
MIT
