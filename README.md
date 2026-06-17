# 🤖 AI Chatbot with Groq

A modern, interactive AI chatbot built with Streamlit and powered by Groq's high-performance language models. Features a clean UI with chat history sidebar, model selection, and real-time streaming responses.

## ✨ Features

- **💬 Real-time Chat Interface** - Smooth, interactive conversation experience
- **📜 Chat History Sidebar** - View all messages with preview and statistics
- **🎨 Modern UI** - Beautiful gradient design with custom CSS styling
- **⚙️ Model Selection** - Choose from multiple Groq models:
  - `llama-3.3-70b-versatile` - Latest Llama 3.3 model
  - `llama-3.1-8b-instant` - Fast and efficient
  - `mixtral-8x7b-32768` - Mistral with 32K context
  - `gemma2-9b-it` - Google's advanced model
- **🎯 Temperature Control** - Adjust creativity level (0.0 to 1.0)
- **⌨️ Typing Animation** - Realistic streaming response effect
- **🗑️ Clear History** - One-click chat history reset
- **📊 Conversation Stats** - Track message counts in real-time
- **🔄 Auto-update** - Sidebar updates automatically with new messages

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Backend**: LangChain
- **AI Models**: Groq API
- **Styling**: Custom CSS
- **Environment**: Python 3.8+

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- Groq API Key ([Get it here](https://console.groq.com))
- Git

### Also access this app using 
https://app-genai-chatbot-suv.streamlit.app/

### Local Setup
1. **Clone the repository**
```bash
git clone https://github.com/yourusername/chatbot-groq.git
cd chatbot-groq
streamlit run chatbot.py


