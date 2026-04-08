from datetime import datetime
import re

def handle_input():
    return input("Enter your query: ").lower().strip()


def detect_intent(query):
    if "hello" in query or "hi" in query:
        return "greeting"
    elif "date" in query:
        return "date"
    elif "time" in query:
        return "time"
    elif "calculate" in query or any(op in query for op in "+-*/"):
        return "calculate"
    elif "bye" in query or "exit" in query:
        return "farewell"
    else:
        return "unknown"


def execute_action(intent, query):
    if intent == "greeting":
        return "Hello! How can I help you?"

    elif intent == "date":
        return "Today's date is: " + datetime.now().strftime("%Y-%m-%d")

    elif intent == "time":
        return "Current time is: " + datetime.now().strftime("%H:%M:%S")

    elif intent == "calculate":
        return calculate(query)

    elif intent == "farewell":
        return "Goodbye!"

    else:
        return "Sorry, I didn't understand that."


def calculate(query):
    try:
        # Extract numbers and operators
        expression = re.findall(r"[0-9+\-*/.]+", query)
        expression = "".join(expression)

        if not expression:
            return "No valid expression found."

        result = eval(expression)
        return f"Result: {expression} = {result}"

    except:
        return "Invalid calculation."


def main():
    print("Simple Rule-Based AI Agent")

    while True:
        query = handle_input()

        if query in ["exit", "bye"]:
            print("Goodbye!")
            break

        intent = detect_intent(query)
        result = execute_action(intent, query)

        print("Agent:", result)


if __name__ == "__main__":
    main()