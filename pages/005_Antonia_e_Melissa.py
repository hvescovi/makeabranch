import streamlit as st

#Titulo muito aura
st.title("Ingressos para musical")
st.write("Um teatro muito aura")

pecas_teatro=['Alice no País da Maravilhas', 'Hamilton', 'Cabaré', 'Wicked', 'Frozen']

pesquisa = st.text_input('Pesquise um musical')
if st.button('Checar disponibilidade'):
    ter = pesquisa.lower() in pecas_teatro
    'Musical está disponível' if have_it else 'Não temos esse musical'