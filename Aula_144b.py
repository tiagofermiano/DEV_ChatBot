import streamlit as st
# import os
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate


#Criar o titulo 
st.title("My ChatBot")


with st.sidebar:

    st.markdown("##  Configurações")
    st.markdown("---")

    groq_key = st.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_...",
        help="Crie sua chave em console.groq.com/keys"
    )
    
    #Criação de contexto para o chatbot
    st.markdown("...")
    
    contexto = st.text_area(
        "Contexto do ChatBot",
        value="Você é um assistente academico da univille especialista em Inteligencia Artificial."
            "Defina o comportamento do seu chatbot.",
            height=150
    )
    
    ## Escolher Modelo IA
    
    modelo = st.selectbox(
        "Escolha o modelo",
        options=[
            "llama3-8b-8192",
            "mixtral-8x7b-32768",
            "llama3-70b-8192",
        ]
    )
    
    ##Configurações de temperatura e top_p
    temperatura = st.slider(
        "Temperatura",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.01
    )
    
    ##Controle de Memoria
    st.markdown("---")
    
    if st.button("Limpar Conversa"):
        st.session_state.mensagens = []
        st.rerun()

    ##Nome do desenvolvedor
    st.markdown("---")
    st.markdown(
        "<small> Desenvolvido por Tiago Fermiano</small>"
)
unsafe_allow_html=True

        