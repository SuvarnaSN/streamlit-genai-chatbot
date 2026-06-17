from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq
import time

# Load env variables
load_dotenv()

# Function to load CSS
def load_css(file_name):
    with open(file_name, "r") as f:
        css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# Streamlit page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide",  # Changed to wide to accommodate sidebar
    initial_sidebar_state="expanded"  # Sidebar expanded by default
)

# Load CSS
load_css("style.css")

# Title with styling (moved to main area)
st.markdown("""
    <div class="title-container">
        <h1>🤖 AI Chatbot</h1>
        <p>Powered by Groq · Your intelligent conversation partner</p>
    </div>
""", unsafe_allow_html=True)

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "groq_model" not in st.session_state:
    st.session_state.groq_model = "llama-3.1-8b-instant"

# Sidebar for chat history
with st.sidebar:
    st.markdown("### 📜 Chat History")
    st.divider()
    
    # Display chat history in sidebar
    if len(st.session_state.chat_history) == 0:
        st.info("No messages yet. Start a conversation!")
    else:
        # Show conversation stats
        st.caption(f"**Total Messages:** {len(st.session_state.chat_history)}")
        user_msgs = sum(1 for m in st.session_state.chat_history if m["role"] == "user")
        assistant_msgs = sum(1 for m in st.session_state.chat_history if m["role"] == "assistant")
        st.caption(f"**👤 You:** {user_msgs} messages")
        st.caption(f"**🤖 Assistant:** {assistant_msgs} messages")
        st.divider()
        
        # Display all messages in sidebar with timestamps (if available) or numbering
        for idx, message in enumerate(st.session_state.chat_history, 1):
            role_icon = "👤" if message["role"] == "user" else "🤖"
            # Truncate long messages for sidebar display
            content_preview = message["content"][:60] + "..." if len(message["content"]) > 60 else message["content"]
            st.caption(f"{role_icon} **{message['role'].title()} {idx}:** {content_preview}")
    
    st.divider()
    
    # Settings in sidebar below history
    st.markdown("### ⚙️ Settings")
    
    model_option = st.selectbox(
        "Choose Model",
        [
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant", 
            "mixtral-8x7b-32768",
            "gemma2-9b-it"
        ],
        index=1,
        help="Select the AI model to use"
    )
    st.session_state.groq_model = model_option
    
    temperature = st.slider(
        "Creativity Level",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Higher values make responses more creative but less focused"
    )
    
    st.divider()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()
    
    st.divider()
    
    # Status
    st.markdown("### 📊 Status")
    st.markdown('<span class="status-indicator"></span> <span style="color: #4CAF50; font-weight: 500;">Online</span>', unsafe_allow_html=True)

# Main chat area
# Display chat messages in main area
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input at bottom
if prompt := st.chat_input("💭 Type your message here..."):
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    
    # Generate AI response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            # Initialize Groq model
            llm = ChatGroq(
                model=st.session_state.groq_model,
                temperature=temperature
            )
            
            # Prepare conversation history. This is the first element or message in the chat history
            conversation = [{"role": "system", "content": "You are a helpful assistant."}]
            # ["user":"usermessage", "assistant":"assistantmessage"]
            for msg in st.session_state.chat_history:
                conversation.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
            
            # Get response
            # This sends the conversation to the LLM and gets the response.
            response = llm.invoke(conversation)
            full_response = response.content
            
            # Stream the response
            for chunk in full_response.split():
                # shows entire response plus blinking cursor effect at the end.
                message_placeholder.markdown(full_response + "▌")
                time.sleep(0.02)
            
            message_placeholder.markdown(full_response)
            
        except Exception as e:
            full_response = f"⚠️ Error: {str(e)}"
            message_placeholder.markdown(full_response)
        
        # Add assistant message to history
        st.session_state.chat_history.append({"role": "assistant", "content": full_response})
    
    # Rerun to update sidebar
    st.rerun()

# Footer
st.divider()
st.caption("💡 Built with Streamlit • LangChain • Groq • Powered by AI")


# 1. Users sends a query
# display query on the screen
# save query to chat history
# send chat history to llm
# 2. LLM processes the query and generates a response
# save response to chat history
# display response on the screen
# all these are repeated for every user query.
# chathisotry = [{"role":"user, "content": "What is the capital of France?"}]
