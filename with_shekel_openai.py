from shekel import budget
from openai import OpenAI

# With shekel — hard $5 daily limit
client = OpenAI()

with budget(max_usd=5.0):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Explain quantum mechanics"}]
    )

print(response.choices[0].message.content)
print("Spending protected by $5 daily limit")