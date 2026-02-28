"""
OpenRouter Agent Demo
An agent that can use tools (calculator, knowledge search) via OpenRouter API
"""

from openai import OpenAI
import re
import os
import json

# Global client variable
api_key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


def calculate_expression(expression):
    """
    Safely evaluate a mathematical expression
    """
    # Remove any non-mathematical characters for safety
    safe_expr = re.sub(r'[^0-9+\-*/(). ]', '', expression)
    if safe_expr.strip() == "":
        return None
    try:
        result = eval(safe_expr)
        return result
    except Exception as e:
        return None


def search_knowledge(query):
    """
    Search the knowledge base for relevant information
    """
    # Knowledge base for information retrieval
    knowledge_base = {
        "python": "Python is a programming language known for its readability and versatility.",
        "openai": "OpenAI is the company that created ChatGPT and GPT models.",
        "ai": "AI stands for Artificial Intelligence, which simulates human intelligence.",
        "openrouter": "OpenRouter is a unified API that provides access to multiple LLM models.",
        "agent": "An agent is an AI system that can perceive, reason, and act autonomously."
    }

    q = query.lower()
    for keyword, value in knowledge_base.items():
        if keyword in q:
            return value
    return None


def query_openrouter_tool_selector(user_input, model="arcee-ai/trinity-large-preview:free"):
    """
    Use OpenRouter to determine which tool to use based on user input
    """
    messages = [
        {
            "role": "system",
            "content": (
                "You're an AI assistant that selects the appropriate tool. "
                "Based on the user's message, decide which tool to use:\n"
                "- 'calculator': for mathematical calculations\n"
                "- 'knowledge_search': for searching information about python, openai, ai, openrouter, or agent\n"
                "- 'none': for general conversation\n\n"
                "Respond ONLY with a valid JSON object like:\n"
                '{ "tool": "calculator", "input": "5 * (4 + 3)" }\n'
                "or\n"
                '{ "tool": "knowledge_search", "input": "what is python" }\n'
                "or\n"
                '{ "tool": "none", "input": "Hello!" }'
            )
        },
        {"role": "user", "content": user_input}
    ]

    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            extra_headers={
                "HTTP-Referer": "https://github.com/vector341/tiny-agent-demo",
                "X-OpenRouter-Title": "Tiny Agent Demo",
            },
            temperature=0.3,  # Lower temperature for more consistent tool selection
        )

        # Parse the response
        content = response.choices[0].message.content.strip()

        # Try to extract JSON from the response
        # Sometimes the model might wrap JSON in code blocks
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        tool_call = json.loads(content)
        return tool_call.get("tool", "none"), tool_call.get("input", user_input)

    except Exception as e:
        print(f"Error in tool selection: {e}")
        return "none", user_input


def query_openrouter(user_input, model="arcee-ai/trinity-large-preview:free"):
    """
    Main agent function that orchestrates tool usage via OpenRouter
    """
    # Step 1: Determine which tool to use
    tool, tool_input = query_openrouter_tool_selector(user_input, model)

    print(f"[Debug] Selected tool: {tool}, Input: {tool_input}")

    # Step 2: Execute the appropriate tool
    if tool == "calculator":
        result = calculate_expression(tool_input)
        if result is not None:
            return f"🧮 Calculation result: {tool_input} = {result}"
        else:
            return "❌ I couldn't compute that expression. Please check the format."

    elif tool == "knowledge_search":
        result = search_knowledge(tool_input)
        if result:
            return f"📚 Knowledge: {result}"
        else:
            return "❌ I couldn't find relevant information in my knowledge base."

    else:
        # General conversation using OpenRouter
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant. Be concise and friendly."
                    },
                    {"role": "user", "content": user_input}
                ],
                extra_headers={
                    "HTTP-Referer": "https://github.com/openrouter-agent-demo",
                    "X-OpenRouter-Title": "OpenRouter Agent Demo",
                },
            )
            return response.choices[0].message.content

        except Exception as e:
            return f"❌ Error communicating with OpenRouter: {e}"


def main():
    """
    Main interactive loop
    """
    print("=" * 60)
    print("🤖 Welcome to OpenRouter Agent Demo!")
    print("=" * 60)
    print("\nI can help you with:")
    print("  • Mathematical calculations (e.g., 'calculate 25 * 4 + 10')")
    print("  • Knowledge queries (e.g., 'what is python?')")
    print("  • General conversation")
    print("\nType 'quit' or 'exit' to stop.\n")

    # Check if API key is set
    if not os.getenv("OPENROUTER_API_KEY"):
        print("⚠️  Warning: OPENROUTER_API_KEY environment variable not set!")
        print("Please set it with: export OPENROUTER_API_KEY='your-key-here'\n")
        return

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ["quit", "exit"]:
                print("\n👋 Agent: Goodbye! Have a great day!")
                break

            if not user_input:
                continue

            # Get response from agent
            response = query_openrouter(user_input)
            print(f"\n🤖 Agent: {response}\n")

        except KeyboardInterrupt:
            print("\n\n👋 Agent: Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
