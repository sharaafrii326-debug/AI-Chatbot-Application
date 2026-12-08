# Chatbot Test Cases

| Test | Input | Expected result |
|---|---|---|
| Normal question | What is Artificial Intelligence? | Gives a clear explanation |
| Follow-up | Can you give me an example? | Uses the previous question as context |
| Context check | What was my previous question? | Identifies the previous user message |
| General question | How can I improve my programming skills? | Gives useful suggestions |
| New topic | Explain photosynthesis | Answers the new topic |
| Empty message | Send an empty message | Shows validation message |
| Long message | More than 4,000 characters | Rejects the message |
| Clear chat | Click Clear chat | Clears the visible conversation and server memory |
| API key missing | Remove GEMINI_API_KEY | Shows a clear configuration error |
| API unavailable | Simulate a network failure | Shows a friendly error message |

Record the actual result as PASS or FAIL after manually running each test.
