# OpenRouter Agent Demo

A simple AI agent built with OpenRouter API that can use tools (calculator, knowledge search) and handle general conversation.

## Features

- **Tool Selection**: Automatically determines which tool to use based on user input
- **Calculator**: Evaluates mathematical expressions safely
- **Knowledge Search**: Searches a knowledge base for information
- **General Conversation**: Handles casual chat and questions
- **OpenRouter Integration**: Uses OpenRouter's unified API to access various LLM models

## Architecture

```
User Input
    ↓
Tool Selector (via OpenRouter)
    ↓
┌───────────┬─────────────────┬──────────────┐
│ Calculator │ Knowledge Search │ Conversation │
└───────────┴─────────────────┴──────────────┘
    ↓
Response to User
```

## Setup

### 1. Install Dependencies
```
pip install -r requirements.txt
```

### 2. Set OpenRouter API Key

Get your API key from [OpenRouter](https://openrouter.ai/keys) and set it as an environment variable:

```bash
export OPENROUTER_API_KEY='your-api-key-here'
```

### 3. Run the Agent

```bash
python openrouter_agent_demo.py
```

## Usage Examples

### Calculator Tool
```
You: calculate 25 * 4 + 10
Agent: 🧮 Calculation result: 25 * 4 + 10 = 110

You: what is (15 + 5) * 3
Agent: 🧮 Calculation result: 15  5  3 = 60
```

### Knowledge Search Tool
```
You: what is python?
Agent: 📚 Knowledge: Python is a programming language known for its readability and versatility.

You: tell me about openrouter
Agent: 📚 Knowledge: OpenRouter is a unified API that provides access to multiple LLM models.
```

### General Conversation
```
You: hello
Agent: Hello! How can I help you today?

You: what's the weather like?
Agent: I don't have access to real-time weather data, but I can help you with calculations,
       knowledge queries, or general conversation!
```

## Code Structure

- `calculate_expression()`: Safely evaluates math expressions
- `search_knowledge()`: Searches the knowledge base
- `query_openrouter_tool_selector()`: Determines which tool to use
- `query_openrouter()`: Main orchestration function
- `main()`: Interactive CLI loop
