from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# Define your model repo and token
repo_id = "mistralai/Mistral-7B-Instruct-v0.2"
YOUR_HUGGINGFACE_TOKEN = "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"

# Create an endpoint LLM (pass params directly, not in model_kwargs)
llm = HuggingFaceEndpoint(
    repo_id=repo_id,
    huggingfacehub_api_token=YOUR_HUGGINGFACE_TOKEN,
    task="text-generation",
    max_new_tokens=128,
    temperature=0.7
)

# Wrap it in ChatHuggingFace
chat_model = ChatHuggingFace(llm=llm)
location = "Shimla"
# Invoke the chat model
response = chat_model.invoke(f""" I am travelling to {location}. What are the top 3 things I can do while I am there. Be very specific and respond as three bullet points """)

print(response.content)
