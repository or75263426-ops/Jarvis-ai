import streamlit as st
import anthropic

st.set_page_config(page_title="Jarvis", page_icon="🤖")
st.title("🤖 Jarvis")

# API key comes from Streamlit secrets, not hardcoded
client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

SYSTEM_PROMPT = """You are Jarvis, a concise personal assistant.
Keep replies short and natural. Be direct and helpful."""

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
if prompt := st.chat_input("Message Jarvis..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        response = client.messages.create(
            model="claude-sonnet-5",
            max_tokens=500,
            system=SYSTEM_PROMPT,
            messages=st.session_state.messages
        )
        reply = response.content[0].text
        placeholder.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
