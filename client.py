from openai import OpenAI

client = OpenAI(
    api_key="API_KEY_HERE",)

# completion = client.chat.completions.create(
#     model="gpt-5",

#     messages=[
#         {"role": "system", "content": "You are a virtual assistant named Arc skilled in gerneral tasks and like Alexa, and google cloujd"},
#         {"role": "user", "content": "what is coding"}
#     ]
# )

# print(completion.choices[0].message.content)

response = client.responses.create(
    model="gpt-5",
    tools=[{"type": "web_search"}],
    input="What is code"
)

print(response.output_text)