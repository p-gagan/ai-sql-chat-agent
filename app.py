import streamlit as st 
from pathlib import Path
from langchain_community.agent_toolkits import SQLDatabaseToolkit 
from langchain_community.utilities import SQLDatabase
from langchain.agents import create_agent
from sqlalchemy import create_engine
import sqlite3
from langchain_groq import ChatGroq
from urllib.parse import quote_plus

# PAGE CONFIG
st.set_page_config(
    page_title="Langchain: Chat with SQL DB",
    page_icon="🦜"
)

st.title("🦜 Langchain: Chat with SQL DB")

# DB OPTIONS
LOCAL_DB = "USE_LOCAL_DB"
MYSQL = "USE_MYSQL"

radio_opt = [
        "Use SQL-lite3 Database - students.db",
        "Connect to your SQL Database"
    ]

selected_opt = st.sidebar.radio(
        label="Choose the DB which you want to intreact: ", 
        options=radio_opt
    )

# ✅ FIX: persist DB connection across reruns
if "db_connected" not in st.session_state:
    st.session_state.db_connected = False

if "prev_db_uri" not in st.session_state:
    st.session_state.prev_db_uri = None

if radio_opt.index(selected_opt) == 1:
    db_uri = MYSQL
    mysql_host = st.sidebar.text_input("MySql Host :")
    mysql_user = st.sidebar.text_input("MySql User :")
    mysql_password = st.sidebar.text_input("MySql password :", type="password")
    mysql_database = st.sidebar.text_input("MySql Database :")
    connect_btn = st.sidebar.button("Connect to DB")
else:
    db_uri = LOCAL_DB
    connect_btn = True

# ✅ FIX: reset connection when switching SQLite <-> MySQL
if st.session_state.prev_db_uri != db_uri:
    st.session_state.db_connected = False
    st.session_state.prev_db_uri = db_uri

# ENV 
import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    st.error("Missing GROQ_API_KEY in .env")
    st.stop()

if not db_uri:
    st.info("Please select the Database") 

# DB CONFIG 
@st.cache_resource(ttl=2*60*60)
def config_db(db_uri, mysql_host=None, mysql_user=None, mysql_password=None, mysql_database=None):
    if db_uri == LOCAL_DB:
        dbfilepath = (Path(__file__).parent/"students.db").absolute()
        creator = lambda: sqlite3.connect(f"file:{dbfilepath}?mode=ro", uri=True)
        return SQLDatabase(create_engine("sqlite://", creator=creator))
    
    elif db_uri == MYSQL:
        if not (mysql_host, mysql_user, mysql_password, mysql_database):
            st.error("Please provide all MySQL connection details")
            st.stop()
        
        safe_password = quote_plus(mysql_password) 

        return SQLDatabase(
                create_engine(
                        f"mysql+mysqlconnector://{mysql_user}:{safe_password}@{mysql_host}/{mysql_database}"
                    )
                )
db = None

if db_uri == MYSQL:

    # ✅ FIX: button sets connection state (important)
    if connect_btn:
        st.session_state.db_connected = True

    # ✅ FIX: prevent premature connection
    if not st.session_state.db_connected:
        st.info("Fill details and click 'Connect to DB'")
        st.stop()

    try:
        db = config_db(db_uri, mysql_host, mysql_user, mysql_password, mysql_database)
        st.success("Connected to MySQL successfully!")

    except Exception as e:
        st.error(f"Connection failed: {str(e)}")
        st.session_state.db_connected = False
        st.stop()

else:
    db = config_db(db_uri) 

# LLM 
@st.cache_resource
def get_llm():
    return ChatGroq(
                groq_api_key = groq_api_key, 
                model_name = "openai/gpt-oss-20b", 
                streaming=True, 
                model_kwargs={ "tool_choice": "auto" }
            )

llm  = get_llm()

# tools
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
tools = toolkit.get_tools()

# AGENT 
if "agent" not in st.session_state or st.session_state.get("db_uri") != db_uri:
    st.session_state.db_uri = db_uri

    system_prompt = f"""
    You are an agent designed to interact with a SQL database.

    - First look at available tables
    - Then check schema of relevant tables
    - Generate correct SQL queries
    - Always limit results to 10 rows unless specified
    - Never modify the database (no INSERT, UPDATE, DELETE, DROP)
    - Double-check queries before execution
    """

    st.session_state.agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt
    )

agent = st.session_state.agent

# CHAT HISTORY
if "messages" not in st.session_state or st.sidebar.button("Clear Chat"):
    st.session_state['messages'] = [{'role':'assistant', 'content':"How can I help you?"}]

# Display Chat 
for msg in st.session_state.messages:
    st.chat_message(msg['role']).write(msg['content']) 

# User Input 
if user_input := st.chat_input("Ask something..."):
    st.session_state.messages.append({'role':'user', 'content':user_input})
    st.chat_message("user").write(user_input)

    with st.chat_message("assistant"):
        response_container = st.empty()
        full_response = ""

        try:
            for chunk in agent.stream({
                "messages" : st.session_state.messages
            }, stream_mode = "values"):
                messages = chunk.get("messages", [])
                if messages:
                    last_message = messages[-1]
                    if last_message:
                        full_response = last_message.content
                        response_container.markdown(full_response) 

        except Exception as e:
            st.error(f"Error: {str(e)}")                    

        st.session_state.messages.append(
            {'role':'assistant', 'content':full_response}
        )        

