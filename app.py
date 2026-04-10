import streamlit as st
import os
from dotenv import load_dotenv
from logic_core import create_research_agent

st.set_page_config(
    page_title="AI Research Assistant", 
    page_icon="🔍", 
    layout="wide"
)

load_dotenv()

if "agent_executor" not in st.session_state:
    with st.spinner("Initializing AI Research Agent..."):
        try:
            st.session_state.agent_executor = create_research_agent()
            st.success("Agent Ready!")
        except Exception as e:
            st.error(f"Failed to initialize agent: {e}")

st.title("🌐 Multi-Source Research Assistant")
st.markdown("""
This application uses **LangChain**, **GitHub Models (GPT-4o)**, and **Tavily Search** to perform real-time web research and provide summarized answers.
""")

with st.sidebar:
    st.header("Project Info")
    st.info("""
    **Developer Portfolio Project**
    - **Backend:** LangChain Agent
    - **LLM:** GPT-4o (via GitHub Token)
    - **Search:** Tavily API
    """)
    if st.button("Clear Conversation"):
        st.rerun()

# 6. User Input Section
query = st.text_input(
    "Enter your research topic:", 
    placeholder="e.g., What are the top AI trends for 2026?"
)

# 7. Execution and Output
if st.button("Start Research"):
    if query:
        # Create a container for the status and result
        with st.chat_message("assistant"):
            st.write(f"Searching for: *{query}*")
            
            with st.spinner("Browsing the web and analyzing data..."):
                try:
                    # Call the agent logic from logic_core.py
                    response = st.session_state.agent_executor.invoke({"input": query})
                    
                    # Display the final synthesized answer
                    st.markdown("### 📊 Final Research Report")
                    st.write(response["output"])
                    
                except Exception as e:
                    st.error(f"An error occurred during research: {e}")
    else:
        st.warning("Please enter a search query first.")

# 8. Footer
st.divider()
st.caption("Powered by LangChain and Streamlit | Created for Professional Portfolio")