import assemblyai as aai
import os
from dotenv import load_dotenv
import streamlit as st
import asyncio
try:
    loop = asyncio.get_event_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

if loop.is_closed():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

from langchain_google_genai import GoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import CharacterTextSplitter
from langchain.chains import RetrievalQA 
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
gapi_key = os.getenv("GOOGLE_API_KEY")

llm = GoogleGenerativeAI(google_api_key= gapi_key, model = "gemini-1.5-flash")

def transcript_audio(file):
    try:
        transcriber = aai.Transcriber()
        transcript= transcriber.transcribe(file)
        if transcript.status == aai.TranscriptStatus.error:
            st.error(f"Failed to transcribe. Error-: {transcript.error}")
            return None
        return transcript.text
    except Exception as e:
        st.error(f"Error occured in AssemblyAI {e}")


# STREAMLIT SIDEBAR 
st.sidebar.title("Configurations 🔑")
st.sidebar.markdown("Enter your AssemblyAI API key")
api_key= st.sidebar.text_input("Enter your api key",type="password",help="Get your api key from https://www.assemblyai.com/dashboard/signup")

uploaded_file = st.sidebar.file_uploader("Upload audio file with format .pdf/.wav", type = ["mp3","wav","m4a"])

# Main area in streamlit
st.set_page_config(page_title="Audio_Rag", page_icon="🎙️", layout="centered")
st.title("RAG over Audio 🎙️")
st.markdown("1. Enter your API keys. 2. Upload an audio file. 3. Ask questions!")

# Session State Initialization
if "retrieval_chain" not in st.session_state:
    st.session_state.retrieval_chain=None
if "current_file_name" not in st.session_state:
    st.session_state.current_file_name=None
if "transcript_text" not in st.session_state:
    st.session_state.transcript_text = None

#st.write(st.session_state)

# Main Logic of Transcription
if api_key:
    aai.settings.api_key = api_key
    if uploaded_file is not None:
        st.markdown("Audio file")
        st.audio(uploaded_file, format="audio/wav")

        if st.session_state.current_file_name != uploaded_file.name:
            st.session_state.current_file_name = uploaded_file.name

            with st.spinner("Transcribing the file.. may take few moments.."):
                with open(uploaded_file.name,"wb")as f:
                    f.write(uploaded_file.getbuffer())

                st.session_state.transcript_text = transcript_audio(uploaded_file)
                os.remove(uploaded_file.name)

            if st.session_state.transcript_text:
                #st.success("Transcription completed successfully!")
                st.sidebar.subheader("Transcripted text of uploaded file 📃")
                st.sidebar.text_area("Text:",st.session_state.transcript_text)

                # RAG------------------------------------------->>>>
                # 1. splitting content of audio and saving it as a list
                text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                doc = text_splitter.create_documents([st.session_state.transcript_text])

                # 2. Embedding doc and vector storage
                embedding = GoogleGenerativeAIEmbeddings(google_api_key=gapi_key, model="embedding-001")
                vectorstore  = FAISS.from_documents(doc,embedding)

                # 3. Creating modern RAG chain
                prompt = ChatPromptTemplate.from_template(
                    """Answer the user's question based only on the following context:
                    <context>{context}</context>
                    Question: {input}"""
                )
                document_chain = create_stuff_documents_chain(llm,prompt)
                retriever = vectorstore.as_retriever()

                # 4. Store the chain in session_state
                st.session_state.retrieval_chain = create_retrieval_chain(retriever, document_chain)


    if st.session_state.retrieval_chain:
        query = st.text_input("Enter your query about the audio:")
        if query:
            if st.session_state.transcript_text:
                with st.spinner("Searching for the answer..."):
                    response = st.session_state.retrieval_chain.invoke({"input":query})

                st.sidebar.subheader("Transcripted text of uploaded file 📃")
                st.sidebar.text_area("Text:",st.session_state.transcript_text)
                st.subheader("Response of your query⚙️: ")
                #st.text_area("Transcripted text", transcript_text)
                st.write(response["answer"])
                
else:
    st.warning("Please enter your API keys in the sidebar to get started.")





