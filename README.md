# GeminiSearchMCP# 🌐 Gemini MCP Server (Python)
A minimal, powerful **Model Context Protocol (MCP) server** that exposes Google’s **Gemini 1.5 models** (with **Google Search Grounding**) as callable tools inside any MCP-compatible AI agent — including **Claude Code in VS Code**, ChatGPT Desktop, Cursor, and more.

This project lets you use **Gemini LLM + Google Search** as local tools, giving your AI agent real-world knowledge and grounded answers.

---

## ✨ Features

- 🔌 **MCP-compliant server** (works with Claude Code, Cursor, ChatGPT, etc.)
- 🔍 **Google Search Grounding** using Gemini Tools API
- 🧠 **LLM text generation** via Gemini 1.5 Flash/Pro
- 🛡️ Service Account authentication (secure, local-only)
- 🧱 Easy tool definitions (add more LLM tools in seconds)
- 🖥️ 100% local execution of MCP layer (no external server hosting)

---

## 📦 Requirements

- Python 3.9+
- Google Cloud project with:
  - **Generative AI API** enabled  
  - **Service Account JSON key**  
- VS Code (optional if you’re using this with Claude Code)
- Claude Code or another MCP client

---

## 🔧 Installation

### Install Python dependencies:

```bash
pip install mcp google-generativeai google-auth
