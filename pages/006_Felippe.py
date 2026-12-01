import streamlit as st

st.set_page_config(page_title="Aplicação geral")

# título da página (H1)
st.title("Seja bem vindo ao nosso site!)")
# texto mostrado na página
st.write("Veja esta maravilhosa aplicação colaborativa!")

# texto usando markdown
st.markdown("""
Várias pessoas contribuíram no
desenvolvimento desta aplicação
""")

# texto de informação
st.info("Visite uma das páginas ao lado.")