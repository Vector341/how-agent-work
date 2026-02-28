"""
Test script for OpenRouter Agent Demo
Run this to test the agent functions without interactive mode
"""

import os
from openrouter_agent_demo import (
    calculate_expression,
    search_knowledge,
    query_openrouter
)

def test_calculator():
    print("=" * 60)
    print("Testing Calculator Tool")
    print("=" * 60)

    test_cases = [
        "5 + 3",
        "10 * (2 + 3)",
        "100 / 4",
        "2 ** 3",
    ]

    for expr in test_cases:
        result = calculate_expression(expr)
        print(f"✓ {expr} = {result}")
    print()


def test_knowledge_search():
    print("=" * 60)
    print("Testing Knowledge Search Tool")
    print("=" * 60)

    queries = [
        "what is python",
        "tell me about openai",
        "explain ai",
        "unknown topic"
    ]

    for query in queries:
        result = search_knowledge(query)
        if result:
            print(f"✓ Query: '{query}'")
            print(f"  Result: {result}")
        else:
            print(f"✗ Query: '{query}' - No result found")
    print()


def test_full_agent():
    print("=" * 60)
    print("Testing Full Agent (requires API key)")
    print("=" * 60)

    if not os.getenv("OPENROUTER_API_KEY"):
        print("⚠️  Skipping: OPENROUTER_API_KEY not set")
        print("   Set it with: export OPENROUTER_API_KEY='your-key'\n")
        return

    test_inputs = [
        "calculate 15 + 25",
        "what is openrouter?",
        "hello, how are you?"
    ]

    for user_input in test_inputs:
        print(f"\n🧪 Testing: '{user_input}'")
        try:
            response = query_openrouter(user_input)
            print(f"✓ Response: {response}")
        except Exception as e:
            print(f"✗ Error: {e}")
    print()


if __name__ == "__main__":
    print("\n🧪 OpenRouter Agent Demo - Test Suite\n")

    test_calculator()
    test_knowledge_search()
    test_full_agent()

    print("=" * 60)
    print("✅ Tests Complete!")
    print("=" * 60)
    print("\nTo run the interactive agent:")
    print("  python openrouter_agent_demo.py\n")
