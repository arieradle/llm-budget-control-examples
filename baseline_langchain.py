from langchain.chat_models import ChatOpenAI

# Without shekel — no cost visibility
llm = ChatOpenAI(model="gpt-4o-mini")

result = llm.invoke("Explain quantum mechanics")

print(result)
print("Note: No budget protection\!")