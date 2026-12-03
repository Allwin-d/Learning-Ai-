from ollama_client import generate_response


system_prompt = """
You are a Python programming tutor.
Explain concepts in simple language.
Always provide practical examples.
"""

user_prompt = input("Enter the user Prompt:\n")

response = generate_response(system_prompt,user_prompt);

print(f"Response : {response}")