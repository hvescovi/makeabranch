# A very cool page
import streamlit as st

# dicionário contendo dados
dados = {
    "Name": ["Ana", "Bruno", "Carlos"],
    "Age": [25, 30, 28]
}

st.title("User Interaction Page")
st.write("This is the second subpage.")

name = st.text_input("Type in your name:")
age = st.number_input("Type in your age:", step=1)

# se clicar no botão "Enviar"
if st.button("Send"):
    # se foi preenchido o nome e a idade
    if age and name:
        st.success(f"Hello, {name}! Your age is {age}.")
        st.dataframe(dados['Name'].append(name)) # os dados são exibidos em um "dataframe"
        st.dataframe(dados['Age'].append(age))
    else:
        st.warning("Please, type in your name and age.")

# se clicar no botão de "Voltar"...
if st.button("Click here to go to page '001_Hylson'"):
    # "vai" para a página inicial
    st.switch_page("pages/001_Hylson.py")
    