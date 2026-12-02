import streamlit as st
import random

st.set_page_config(
    page_title="Aventura na Masmorra",
    page_icon="⚔️",
    layout="centered"
)

# Inicialização do jogo
if "vida" not in st.session_state:
    st.session_state.vida = 100
    st.session_state.ouro = 0
    st.session_state.pocoes = 2
    st.session_state.rodadas = 0
    st.session_state.historico = []
    st.session_state.game_over = False

def registrar(mensagem):
    st.session_state.historico.insert(0, mensagem)

def explorar():
    if st.session_state.game_over:
        return

    st.session_state.rodadas += 1
    evento = random.choice([
        "ouro", "monstro", "pocao", "bau", "nada"
    ])

    if evento == "ouro":
        ganho = random.randint(10, 30)
        st.session_state.ouro += ganho
        registrar(f"Você encontrou {ganho} moedas de ouro!")

    elif evento == "monstro":
        dano = random.randint(10, 35)
        st.session_state.vida -= dano
        registrar(f"Um monstro atacou! Você perdeu {dano} de vida.")

    elif evento == "pocao":
        st.session_state.pocoes += 1
        registrar("Você encontrou uma poção!")

    elif evento == "bau":
        premio = random.randint(30, 60)
        st.session_state.ouro += premio
        registrar(f"Você encontrou um baú com {premio} moedas!")

    else:
        registrar("Você explorou a sala, mas não encontrou nada.")

    verificar_fim()

def usar_pocao():
    if st.session_state.pocoes > 0:
        if st.session_state.vida < 100:
            st.session_state.vida = min(
                100, st.session_state.vida + 30
            )
            st.session_state.pocoes -= 1
            registrar("Você usou uma poção e recuperou vida!")
        else:
            registrar("Sua vida já está cheia!")
    else:
        registrar("Você não possui poções!")

def verificar_fim():
    if st.session_state.vida <= 0:
        st.session_state.vida = 0
        st.session_state.game_over = True

def reiniciar():
    for chave in [
        "vida", "ouro", "pocoes",
        "rodadas", "historico", "game_over"
    ]:
        if chave in st.session_state:
            del st.session_state[chave]

    st.rerun()

# Interface
st.title("Aventura na Masmorra")
st.caption("Explore, encontre tesouros e sobreviva aos perigos.")

st.divider()

# Status
col1, col2, col3 = st.columns(3)

col1.metric("Vida", f"{st.session_state.vida}/100")
col2.metric("Ouro", st.session_state.ouro)
col3.metric("Poções", st.session_state.pocoes)

st.progress(st.session_state.vida / 100)

st.divider()

# Área principal
if not st.session_state.game_over:

    st.subheader("O que deseja fazer?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Explorar masmorra", use_container_width=True):
            explorar()
            st.rerun()

    with col2:
        if st.button("Usar poção", use_container_width=True):
            usar_pocao()
            st.rerun()

else:
    st.error("GAME OVER! Você foi derrotado.")

    st.write(f"Total de ouro conquistado: {st.session_state.ouro}")
    st.write(f"Salas exploradas: {st.session_state.rodadas}")

    if st.button("Jogar novamente"):
        reiniciar()

st.divider()

# Histórico
st.subheader("Histórico da aventura")

if st.session_state.historico:
    for evento in st.session_state.historico[:10]:
        st.write("- " + evento)
else:
    st.info("Sua aventura ainda não começou.")

st.divider()

st.caption(
    f"Salas exploradas: {st.session_state.rodadas}"
)