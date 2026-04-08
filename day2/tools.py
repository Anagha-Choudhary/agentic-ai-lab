import datetime


# -------- TOOL 1: CALCULATOR -------- #
def calculator(query):
    try:
        expression = "".join([c for c in query if c in "0123456789+-*/."])
        if not expression:
            return "No valid expression found."
        result = eval(expression)
        return f"{expression} = {result}"
    except:
        return "Invalid calculation"


# -------- TOOL 2: WEATHER -------- #
def weather(query):
    if "mumbai" in query:
        return "Weather in Mumbai: Hot and humid, 33°C"
    elif "london" in query:
        return "Weather in London: Cloudy, 15°C"
    else:
        return "Weather data not available (mock response)"


# -------- TOOL 3: SUMMARIZER -------- #
def summarizer(query):
    text = query.replace("summarize", "").strip()
    if not text:
        return "Please provide text to summarize"
    return text[:50] + "..."


# -------- TOOL 4: DATE/TIME -------- #
def datetime_tool(query):
    now = datetime.datetime.now()

    has_date = "date" in query
    has_time = "time" in query

    if has_date and has_time:
        return f"Date: {now.strftime('%Y-%m-%d')} | Time: {now.strftime('%H:%M:%S')}"
    elif has_time:
        return f"Time: {now.strftime('%H:%M:%S')}"
    elif has_date:
        return f"Date: {now.strftime('%Y-%m-%d')}"
    else:
        return f"Date: {now.strftime('%Y-%m-%d')}"