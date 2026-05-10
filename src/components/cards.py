import streamlit as st
from src.services.api_service import ApiService


def render_book_card(book):
    # Criamos um container para o card
    with st.container():
        # Colunas: Esquerda para info, Direita para o botão
        col1, col2 = st.columns([0.85, 0.15])

        with col1:
            st.markdown(f"### {book['title']}")
            st.markdown(f"*{book['author']}*")

        with col2:
            # Lógica do ícone de favorito
            is_fav = book.get('is_favorite', False)
            icon = "❤️" if is_fav else "🤍"

            # O botão chama o serviço e recarrega a página para refletir a mudança
            if st.button(icon, key=f"fav_{book['id']}"):
                success = ApiService.toggle_favorite(book['id'])
                if success:
                    st.rerun()