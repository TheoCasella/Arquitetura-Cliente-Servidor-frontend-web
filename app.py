import streamlit as st
from src.services.api_service import ApiService
from src.components.cards import render_book_card

# 1. Configuração da Página
st.set_page_config(page_title="Livraria Online", layout="centered")

# 2. Injeção de CSS (aponta para a pasta assets)
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("📚 Minha Livraria")

# 3. Barra de Busca (igual ao repositório de referência)
search_query = st.text_input("", placeholder="Pesquise por um título de livro...")

# 4. Busca de Dados via Service
books = ApiService.get_books(search_query)

# 5. Renderização via Componentes
if books:
    for book in books:
        render_book_card(book)
else:
    st.info("Nenhum livro encontrado.")