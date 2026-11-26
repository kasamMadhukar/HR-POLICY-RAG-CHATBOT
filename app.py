import streamlit as st

from pipeline import ask, build_hr_assistant


# Page configuration
st.set_page_config(
    page_title="HR Policy Assistant",
    page_icon="🤖"
)

st.title("🤖 HR Policy Assistant")

st.caption(
    "Ask me anything about the company HR policy document."
)


# Build the assistant only once
@st.cache_resource(
    show_spinner="Setting up the assistant (only happens once)..."
)
def get_agent():
    return build_hr_assistant()


agent = get_agent()


# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Show the past conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Get a new question from the user
question = st.chat_input("Ask a question about HR policy...")


if question:

    # Store user's question
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    # Display user's message
    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask(agent, question)

        st.markdown(answer)

    # Store assistant's response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )