import ollama
print(ollama);

def generate_response(system_prompt,user_prompt) : 
    response = ollama.chat(
        model="llama3.2:1b",
        messages=[{
            "role" : "system",
            "content" : system_prompt
        },{
            "role" : "user",
            "content" : user_prompt
        }]
    )

    return response["message"]["content"]