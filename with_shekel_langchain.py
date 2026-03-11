from shekel import budget
from langchain.chat_models import ChatOpenAI

# With shekel — hard $5 daily limit
llm = ChatOpenAI(model="gpt-4o-mini")

with budget(max_usd=5.0):
    result = llm.invoke("Explain quantum mechanics")

print(result)
print("Spending protected by $5 daily limit")