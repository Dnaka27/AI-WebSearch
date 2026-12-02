import os

import streamlit as st
from dotenv import load_dotenv

from src.export import to_markdown, to_pdf
from src.search import DEFAULT_MODEL_ID, ask, get_client

load_dotenv()

st.set_page_config(page_title="AI Web Search", layout="centered")

st.title("AI Web Search")
st.caption(
    "Pergunte qualquer coisa e a IA busca informações atualizadas na web "
    "usando o Gemini com Google Search grounding."
)

with st.sidebar:
    st.header("Configuração")
    api_key = os.getenv("GEMINI_API_KEY") or st.text_input("GEMINI_API_KEY", type="password")
    model_id = st.selectbox("Modelo", ["gemini-3.6-flash", "gemini-3.5-pro"], index=0)
    st.caption("Obtenha sua chave em [Google AI Studio](https://aistudio.google.com/).")

query = st.text_area(
    "O que você quer pesquisar?",
    placeholder="Ex.: últimas notícias sobre inteligência artificial no Brasil",
)

if st.button("Pesquisar", type="primary", disabled=not query.strip()):
    if not api_key:
        st.error("Informe sua GEMINI_API_KEY na barra lateral ou no arquivo .env.")
    else:
        with st.spinner("Buscando..."):
            try:
                client = get_client(api_key)
                result = ask(client, query, model_id or DEFAULT_MODEL_ID)
                st.session_state["query"] = query
                st.session_state["result"] = result
            except Exception as exc:
                st.session_state.pop("result", None)
                st.error(f"Erro ao consultar a API: {exc}")

if "result" in st.session_state:
    result = st.session_state["result"]
    stored_query = st.session_state["query"]

    with st.expander("Resposta da IA", expanded=False):
        st.markdown(result.text)

    if result.sources:
        st.subheader("Fontes")
        for i, source in enumerate(result.sources, start=1):
            st.markdown(f"{i}. [{source.title}]({source.uri})")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "Exportar Markdown",
            data=to_markdown(stored_query, result),
            file_name="pesquisa.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with col2:
        st.download_button(
            "Exportar PDF",
            data=to_pdf(stored_query, result),
            file_name="pesquisa.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
