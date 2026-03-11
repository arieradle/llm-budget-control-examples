from openai import OpenAI

# Without shekel — no limits
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Explain quantum mechanics"}]
)

print(response.choices[0].message.content)
print("Note: No budget protection\!")