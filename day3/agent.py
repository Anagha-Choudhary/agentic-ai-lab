import os
import logging
from google import genai
from dotenv import load_dotenv
from tools import calculator, weather, summarizer

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("CRITICAL ERROR: GEMINI_API_KEY is missing from .env")
    exit()

client = genai.Client(api_key=api_key)

logging.basicConfig(
    filename="agent.log", 
    level=logging.INFO, 
    format='%(asctime)s - %(message)s',
    force=True
)

def get_gemini_decision(query):
    prompt = f"""
    Return ONLY the name of the tool to use for: "{query}"
    Tools: calculator, weather, summarizer.
    If no tool fits, return 'unknown'.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview", 
            contents=prompt
        )
        return response.text.strip().lower()
    except Exception as e:
        print(f"\n[API ERROR]: {e}")
        return "unknown"
    
def fallback_decision(query):
    if "weather" in query:
        return "weather"
    elif any(op in query for op in "+-*/") or "calculate" in query:
        return "calculator"
    elif "summarize" in query:
        return "summarizer"
    return "unknown"

def main():
    print("--- LLM-Based Agent ---")
    
    while True:
        query = input("\nEnter query (or 'exit'): ").strip()
        if query.lower() == 'exit': break
        if not query: continue

        tool = get_gemini_decision(query)

        if tool == "unknown":
            tool = fallback_decision(query)

        if tool == "calculator":
            result = calculator(query)
        elif tool == "weather":
            result = weather(query)
        elif tool == "summarizer":
            result = summarizer(query)
        else:
            result = "No matching tool found."

        print(f"Decision: {tool}")
        print(f"Result: {result}")

        log_entry = f"Query: {query} | Tool: {tool} | Result: {result}"
        logging.info(log_entry)

if __name__ == "__main__":
    main()