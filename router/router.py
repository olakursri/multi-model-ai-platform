from models import claude, gemini

def route(prompt, task_type):
    if task_type == "coding":
        return claude.generate(prompt)
    else:
        return gemini.generate(prompt)