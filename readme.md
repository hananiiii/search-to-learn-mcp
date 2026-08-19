#  learn-mcp

A **Model Context Protocol (MCP) server** that helps you find the best GitHub resources to learn any technology — instantly, from your AI assistant.

Give it a keyword like `"fastapi"` or `"transformers"` and it searches GitHub for top repos, curated awesome lists, and beginner-friendly projects.

---

##  Tools

| Tool | Description |
|---|---|
| `search_repos` | Search GitHub repos by keyword, sorted by stars |
| `search_awesome_lists` | Find curated `awesome-{keyword}` learning lists |
| `search_beginner_repos` | Filter for repos tagged beginner-friendly or tutorial |
| `get_repo_readme_summary` | Preview a repo's README before cloning |

---

## 🚀 Quickstart

### 1. Clone and install

```bash
git clone https://github.com/hananiiii/search-to-learn.git
cd learn-mcp
pip install -r requirements.txt
```

### 2. Run the server (STDIO)

```bash
python server.py
```

### 3. Connect to Claude Desktop

Add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "learn-mcp": {
      "command": "python",
      "args": ["/absolute/path/to/learn-mcp/server.py"]
    }
  }
}
```

Then restart Claude Desktop — the tools will appear automatically.

---

##  Example prompts

Once connected to Claude Desktop, you can ask:

- *"Search for the best FastAPI repos on GitHub"*
- *"Find an awesome list for machine learning"*
- *"What beginner repos exist for Docker?"*
- *"Give me a preview of the tiangolo/fastapi README"*

---

## 📁 Project structure

```
learn-mcp/
├── server.py          # MCP server — all 4 tools defined here
├── requirements.txt   # Dependencies: fastmcp, httpx
└── README.md
```

---

## ⚠️ Rate limits

The GitHub Search API allows **10 requests/minute** for unauthenticated users. If you hit the limit, add a personal access token:

```python
# In server.py, add to HEADERS:
HEADERS = {
    "Authorization": "Bearer YOUR_TOKEN",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}
```

Generate one at: [github.com/settings/tokens](https://github.com/settings/tokens) (no scopes needed for public search).

---

## 🧠 Built with

- [FastMCP](https://github.com/jlowin/fastmcp) — Python framework for MCP servers
- [GitHub REST API](https://docs.github.com/en/rest) — public, no key required for basic use
- [httpx](https://www.python-httpx.org/) — async-ready HTTP client

---

## 📌 Why this exists

When learning a new technology, the hardest part is knowing *where to start*. This MCP server brings GitHub's search directly into your AI assistant, so instead of switching tabs, you just ask.

