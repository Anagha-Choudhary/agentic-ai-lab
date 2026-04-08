from tools import calculator, weather, summarizer, datetime_tool


def select_tool(query):
    query = query.lower()

    if "weather" in query:
        return "weather"
    elif "calculate" in query or any(op in query for op in "+-*/"):
        return "calculator"
    elif "summarize" in query:
        return "summarizer"
    elif "date" in query or "time" in query:
        return "datetime"
    else:
        return None


def run_agent():
    print("Tool-Using Agent")

    while True:
        query = input("\nYou: ").lower()

        if query in ["exit", "bye"]:
            print("Agent: Goodbye!")
            break

        tool = select_tool(query)

        if tool == "calculator":
            result = calculator(query)
        elif tool == "weather":
            result = weather(query)
        elif tool == "summarizer":
            result = summarizer(query)
        elif tool == "datetime":
            result = datetime_tool(query)
        else:
            result = "No suitable tool found."

        print(f"Agent [{tool}]: {result}")


if __name__ == "__main__":
    run_agent()