# 🔍 Multi-Source AI Research Assistant

A professional-grade autonomous AI Agent capable of conducting real-time web research, synthesizing information from multiple sources, and providing factual reports. This project demonstrates the implementation of ReAct (Reasoning and Acting) patterns using LangChain and cutting-edge LLMs.

---

## 🌟 Overview

Standard LLMs suffer from "Knowledge Cutoffs." This assistant solves that problem by using an agentic workflow. It doesn't just guess; it "thinks," searches the internet using the Tavily API, evaluates the search results, and summarizes the findings into a cohesive answer.

### Key Features:
- Autonomous Web Browsing:** Uses Tavily Search to access up-to-date data.
- Smart Reasoning: Implements `create_openai_functions_agent` for complex decision-making.
- Interactive UI: A modern, user-friendly dashboard built with Streamlit.
- Secure Configuration: Full integration with `.env` for API key management.
- Advanced Model Support: Powered by GPT-4o via the GitHub Models inference API.

---

## 🏗️ Architecture

The system follows a modular architecture:

1. Frontend (app.py): Handles user input, session state management, and real-time output rendering.
2. Logic Core (logic_core.py): - Initializes the LLM (GPT-4o).
    - Defines the toolset (Tavily Search).
    - Pulls standardized prompts from the LangChain Hub.
    - Manages the `AgentExecutor` loop.
3. Environment: Securely stores credentials via python-dotenv.

---

## 🛠️ Tech Stack

- Orchestration: LangChain
- LLM: OpenAI GPT-4o (via GitHub Models)
- Search Tool: Tavily AI
- Frontend: Streamlit
- Environment Management: Python-dotenv

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- A GitHub Personal Access Token (with Model access)
- A Tavily API Key