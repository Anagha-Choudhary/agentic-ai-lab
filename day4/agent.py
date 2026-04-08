import re
from tools import calculator, weather


def extract_numbers(query, context):
    numbers = [int(n) for n in re.findall(r'\d+', query)]
    context["numbers"] = numbers
    print("Step 1 - Numbers:", numbers)


def compute_average(query, context):
    nums = context.get("numbers", [])
    if not nums:
        print("No numbers found.")
        return
    avg = sum(nums) / len(nums)
    context["average"] = avg
    print("Step 2 - Average:", avg)


def generate_summary(query, context):
    if "average" in context:
        summary = f"The average is {context['average']}."
    elif "calc" in context:
        summary = f"Calculation result: {context['calc']}"
    elif "weather" in context:
        summary = f"Weather info: {context['weather']}"
    else:
        summary = "Nothing to summarize."

    context["summary"] = summary
    print("Step 3 - Summary:", summary)


def calculate_step(query, context):
    result = calculator(query)
    context["calc"] = result
    print("Step 1 - Calculation:", result)


def weather_step(query, context):
    result = weather(query)
    context["weather"] = result
    print("Step 1 - Weather:", result)


def plan_steps(query):
    query = query.lower()

    if "average" in query:
        return ["extract", "average", "summary"]

    elif "calculate" in query or any(op in query for op in "+-*/"):
        return ["calculate", "summary"]

    elif "weather" in query:
        return ["weather", "summary"]

    else:
        return []


def execute_plan(query):
    steps = plan_steps(query)
    context = {}

    print("\nPlan:", steps)

    for step in steps:
        if step == "extract":
            extract_numbers(query, context)

        elif step == "average":
            compute_average(query, context)

        elif step == "calculate":
            calculate_step(query, context)

        elif step == "weather":
            weather_step(query, context)

        elif step == "summary":
            generate_summary(query, context)

    return context.get("summary", "No result")


def main():
    print("Multi-Step Agent")

    while True:
        query = input("\nEnter query: ").lower()

        if query in ["exit", "bye"]:
            print("Goodbye!")
            break

        result = execute_plan(query)
        print("Final Output:", result)


if __name__ == "__main__":
    main()