# Social-to-Lead Agent (AutoStream)

## How to Run

1. python3 -m venv venv
2. source venv/bin/activate
3. pip install -r requirements.txt
4. streamlit run streamlit_app.py

## Architecture

This project uses LangGraph to design a conversational AI agent as a state machine. Each node represents a step such as intent detection, knowledge retrieval, lead capture, and fallback response.

Intent detection classifies user input into greeting, pricing, or high-intent categories. Based on this, the agent routes the conversation to the appropriate node.

The RAG system retrieves relevant information from a structured JSON knowledge base containing pricing and policies. This ensures accurate and consistent responses.

State is maintained across multiple turns using LangGraph, allowing the agent to collect lead details step-by-step. Once all required inputs are collected, a mock API function simulates lead capture.

## WhatsApp Integration

This system can be integrated with WhatsApp using Twilio Webhooks. User messages are sent to a backend server (Flask/FastAPI), which processes them through the agent and returns responses via Twilio API.
