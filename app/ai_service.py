from groq import Groq
import os

# Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_ai(prompt: str):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content

def generate_end_of_day_summary(tasks):

    if not tasks:
        return "No tasks available for today."

    task_list = ""

    for task in tasks:
        status = "Completed" if task.completed else "Pending"

        task_list += (
            f"- {task.title} "
            f"(Priority: {task.priority}, "
            f"Category: {task.category}, "
            f"Status: {status})\n"
        )

    prompt = f"""
You are an AI Productivity Coach.

Here are today's tasks:

{task_list}

Generate:

1. A short summary of today's work.
2. Mention completed and pending work.
3. Give one motivational sentence.
4. Keep the response under 150 words.
"""

    return ask_ai(prompt)

def generate_tomorrow_plan(tasks):

    if not tasks:
        return "No pending tasks for tomorrow."

    pending_tasks = ""

    for task in tasks:

        if not task.completed:

            pending_tasks += (
                f"- {task.title} "
                f"(Priority: {task.priority}, "
                f"Category: {task.category})\n"
            )

    prompt = f"""
You are an AI Productivity Coach.

These are tomorrow's pending tasks:

{pending_tasks}

Create a practical plan for tomorrow.

Rules:
1. Prioritize High priority tasks.
2. Suggest a logical order.
3. Keep it under 150 words.
4. End with one motivational sentence.
"""

    return ask_ai(prompt)

def generate_productivity_tips(tasks):

    if not tasks:
        return "No tasks available."

    task_list = ""

    for task in tasks:

        status = "Completed" if task.completed else "Pending"

        task_list += (
            f"- {task.title} "
            f"(Priority: {task.priority}, "
            f"Category: {task.category}, "
            f"Status: {status})\n"
        )

    prompt = f"""
You are an AI Productivity Coach.

These are today's tasks:

{task_list}

Give 5 practical productivity tips based on these tasks.

Rules:
1. Keep each tip short.
2. Focus on productivity and time management.
3. Mention priorities if useful.
4. End with one motivational sentence.
"""

    return ask_ai(prompt)