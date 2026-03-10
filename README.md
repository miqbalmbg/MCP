# 🌦 MCP Weather Server

### Model Context Protocol (MCP) Tool Server for AI Assistants

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Fly.io](https://img.shields.io/badge/Deployed-Fly.io-purple)
![Protocol](https://img.shields.io/badge/AI-MCP-green)

A **production-ready Model Context Protocol (MCP) server** that enables AI assistants such as **Claude Desktop** to access **real-time weather data** through external APIs.

This project demonstrates how to build and deploy **AI tool servers** that extend Large Language Models with external capabilities.

The server exposes weather tools that AI models can call dynamically using the MCP protocol.

---

# 🌍 Live MCP Server

Public MCP endpoint:

```
https://weather-empty-morning-1457.fly.dev/mcp
```

This server is deployed on **Fly.io** and accessible to MCP-compatible AI clients.

---

# 🚀 Features

✔ MCP server implementing the **Model Context Protocol**
✔ AI tool integration with **Claude Desktop**
✔ Async Python architecture using **httpx + Starlette**
✔ Containerized deployment using **Docker**
✔ Cloud deployment via **Fly.io**
✔ Real-time weather data from **National Weather Service API**

---

# 🧠 MCP Tools Provided

## 1️⃣ get_alerts(state)

Returns active weather alerts for a US state.

Example:

```
get_alerts("CA")
```

Returns:

* Alert event
* Affected area
* Severity level
* Description
* Safety instructions

---

## 2️⃣ get_forecast(latitude, longitude)

Returns a multi-period weather forecast.

Example:

```
get_forecast(40.7128, -74.0060)
```

Returns:

* Temperature
* Wind speed and direction
* Detailed forecast summary

---

# 🏗 Architecture

```
User
 │
 ▼
Claude Desktop
 │
 ▼
mcp-remote bridge
 │
 ▼
MCP Server (Fly.io)
 │
 ▼
National Weather Service API
```

The MCP server exposes tools using **Streamable HTTP transport**, allowing AI models to securely call functions over HTTPS.

---

# 📁 Project Structure

```
MCP
│
├── weather
│   ├── weather.py
│   ├── Dockerfile
│   ├── fly.toml
│   └── requirements.txt
│
├── weather_mcp.pptx
└── weather_mcp_guide.docx
```

### weather/

Contains the MCP server implementation and deployment configuration.

### weather_mcp.pptx

Architecture overview presentation.

### weather_mcp_guide.docx

Complete technical explanation of the MCP server implementation.

---

# ⚙️ Tech Stack

| Layer            | Technology                   |
| ---------------- | ---------------------------- |
| Language         | Python 3.11                  |
| AI Protocol      | Model Context Protocol (MCP) |
| Framework        | FastMCP                      |
| Web Layer        | Starlette / ASGI             |
| HTTP Client      | httpx                        |
| Containerization | Docker                       |
| Cloud            | Fly.io                       |
| AI Client        | Claude Desktop               |

---

# 🧪 Running Locally

### 1️⃣ Clone the repository

```
git clone https://github.com/miqbalmbg/MCP.git
cd MCP/weather
```

---

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Start the MCP server

```
uvicorn weather:app --host 0.0.0.0 --port 8080
```

Server endpoint:

```
http://localhost:8080/mcp
```

---

# 🐳 Run with Docker

### Build Docker image

```
docker build -t weather-mcp .
```

### Run container

```
docker run -p 8080:8080 weather-mcp
```

---

# ☁️ Deploy to Fly.io

Install Fly CLI:

```
curl -L https://fly.io/install.sh | sh
```

Login:

```
fly auth login
```

Deploy:

```
fly launch
fly deploy
```

After deployment your MCP endpoint will be:

```
https://weather-empty-morning-1457.fly.dev/mcp
```

---

# ⚙️ Fly.io Configuration

The deployment configuration is defined in **fly.toml**.

```
app = "weather-empty-morning-1457"
primary_region = "sin"

[http_service]
internal_port = 8080
force_https = true
auto_stop_machines = "stop"
auto_start_machines = true
min_machines_running = 1
processes = ["app"]

[[vm]]
memory = "1gb"
cpu_kind = "shared"
cpus = 1
memory_mb = 1024
```

### Configuration Overview

| Setting              | Description                        |
| -------------------- | ---------------------------------- |
| primary_region       | Deploys server in Singapore        |
| internal_port        | Port used by Uvicorn               |
| force_https          | Redirects all traffic to HTTPS     |
| auto_stop_machines   | Stops server when idle             |
| auto_start_machines  | Restarts when request arrives      |
| min_machines_running | Keeps at least one instance active |

---

# 🤖 Connecting to Claude Desktop

Edit:

```
claude_desktop_config.json
```

Example configuration:

```json
{
  "mcpServers": {
    "weather": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "mcp-remote@latest",
        "https://weather-empty-morning-1457.fly.dev/mcp"
      ]
    }
  }
}
```

Restart Claude Desktop after updating the configuration.

The AI assistant can now call the MCP tools.

---

# 📊 Example AI Interaction

User prompt:

```
What is the weather forecast in New York?
```

Claude decides to call the MCP tool:

```
get_forecast(40.7128, -74.0060)
```

The MCP server retrieves real-time data and returns the result to Claude, which then generates the final response.

---

# 📚 Documentation

Additional materials included in this repository:

* **weather_mcp.pptx** — architecture explanation
* **weather_mcp_guide.docx** — complete technical walkthrough

These documents cover:

* MCP protocol architecture
* server implementation
* cloud deployment
* debugging techniques

---

# 💡 Why This Project Matters

Modern AI systems require **external tools** to access real-world data.

This project demonstrates how to build infrastructure that enables AI models to:

* access external APIs
* execute tools
* integrate with cloud services
* extend their capabilities beyond static knowledge

This architecture pattern is increasingly used in:

* AI copilots
* AI agent frameworks
* developer tools
* autonomous AI systems

---

# 👤 Author

**M. Iqbal Mauludi**

AI / Software Engineer

Interested in:

* AI infrastructure
* LLM systems
* backend systems
* developer platforms

---

# ⭐ If you find this useful

Give the repository a star!
