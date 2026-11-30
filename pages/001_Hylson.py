import streamlit as st

# título da página (H1)
st.title("Página do Hylson")

st.write("Página criada em 30/11/2026!")

# dicionário contendo dados
dados = {
    "Nome": ["Ana", "Bruno", "Carlos"],
    "Idade": [25, 30, 28]
}

# os dados são exibidos em um "dataframe"
st.dataframe(dados)

# se clicar em um botão chamado "Voltar ao início"...
if st.button("Voltar ao início"):
    # retorna à página inicial
    st.switch_page("Inicio.py")