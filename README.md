This is an MCP client that would be interacting with our multiple MCP servers to perform an action.

Specifications of this MCP client:

1. Built on Streamlit for UI
2. Uses OpenAI model
3. Uses Langgraphs for the execution of the workflow



Two components of our Chatbot

1. Backend
    langgraph workflow

2. Frontend
    Streamlit website


Streaming

In LLM, streaming means the model starts sending tokens (words) as soon as they're generated, instead of waiting for the entire response to be ready before returning it

Why Streaming

1. Faster response time - low drop-off rates
2. Mimics human like conversation (Builds trust, feels alive and keeps the user engaged)
3. Important for Multi-modal UIs
4. Better UX for long output such as code
5. You can cancel midway saving tokens
6. You can interleave UI updates e.g. show "thinking...", show tool results