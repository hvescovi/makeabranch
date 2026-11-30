# A very cool page
import streamlit as st

# dicionário contendo dados
dados = {
    "Name": ["Breno", "Predo", "Fislipe"],
    "Age": [-1, 1000, 2]
}

st.title("MAIS PÁGINA")
st.write("MAIS PÁGINA")

name = st.text_input("DIGITE TEU NOME AÍ:")
age = st.number_input("DIGITA A TUA IDADE TAMBÉM:", step=1)

# se clicar no botão "Enviar"
if st.button("ENVIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAR"):
    # se foi preenchido o nome e a idade
    if age and name:
        st.success(f"OPA, {name}! TÁ AQUI SUA IDADE: {age}.")
        st.dataframe(dados['Name'].append(name)) # os dados são exibidos em um "dataframe"
        st.dataframe(dados['Age'].append(age))
    else:
        st.warning("DIGITE NOME E IDADE DISGRAÇA")

# se clicar no botão de "Voltar"...
if st.button("CLIQUE AQUI PARA IR PARA UMA PÁGINA MELHOR: '002_Julia'"):
    # "vai" para a página inicial
    st.switch_page("pages/002_Julia.py")
    