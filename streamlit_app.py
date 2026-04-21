import streamlit as st
import json

# -------- LOAD KNOWLEDGE BASE --------
with open("knowledge_base.json") as f:
    kb = json.load(f)

# -------- MOCK API --------
def mock_lead_capture(name, email, platform):
    return f"Lead captured successfully: {name}, {email}, {platform}"

# -------- SESSION STATE --------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "lead" not in st.session_state:
    st.session_state.lead = {"step": 0}

st.title("🎬 AutoStream AI Agent")

# -------- DISPLAY CHAT --------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------- USER INPUT --------
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    text = user_input.lower().strip()
    lead = st.session_state.lead

    # -------- LEAD FLOW (HIGHEST PRIORITY) --------
    if lead["step"] > 0:

        if lead["step"] == 1:
            lead["name"] = user_input
            response = "Your email?"
            lead["step"] = 2

        elif lead["step"] == 2:
            lead["email"] = user_input
            response = "Which platform do you create on?"
            lead["step"] = 3

        elif lead["step"] == 3:
            lead["platform"] = user_input
            result = mock_lead_capture(
                lead["name"], lead["email"], lead["platform"]
            )
            response = f"✅ {result}"
            st.session_state.lead = {"step": 0}

    # -------- GREETING --------
    elif text in ["hi", "hello", "hey"]:
        response = "Hey 👋 How can I help you today?"

    # -------- HIGH INTENT (BEFORE PRICING) --------
    elif any(x in text for x in [
        "buy", "try", "subscribe", "start", "signup", "sign up",
        "interested", "want", "i want", "get started", "use this",
        "pro plan", "premium", "yes i want", "let's do it"
    ]):
        response = "Great! What's your name?"
        st.session_state.lead["step"] = 1

    # -------- PRICING (RAG) --------
    elif any(x in text for x in ["price", "pricing", "cost"]):
        response = f"""
### 📊 Pricing

**Basic Plan**
- Price: {kb['pricing']['basic']['price']}
- Videos: {kb['pricing']['basic']['videos']}
- Resolution: {kb['pricing']['basic']['resolution']}

**Pro Plan**
- Price: {kb['pricing']['pro']['price']}
- Videos: {kb['pricing']['pro']['videos']}
- Resolution: {kb['pricing']['pro']['resolution']}
- Features: {kb['pricing']['pro']['features']}
"""

    # -------- POLICIES --------
    elif "refund" in text:
        response = kb["policies"]["refund"]

    elif "support" in text:
        response = kb["policies"]["support"]

    # -------- GENERAL --------
    elif "video" in text:
        response = "AutoStream uses AI to automatically edit videos and add captions."

    # -------- DEFAULT --------
    else:
        response = "AutoStream helps creators automate video editing using AI."

    # -------- SAVE RESPONSE --------
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)