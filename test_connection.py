from config import client, MODEL

response = client.responses.create(
    model=MODEL,
    input="Explain what a fix-and-flip investment is in two sentences."
)

print(response.output_text)