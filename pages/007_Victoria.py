import streamlit as st

st.set_page_config(
    page_title="CineQuiz — Quiz de Filmes",
    page_icon="🎬",
    layout="centered",
)

# Estilo temático de cinema com fundo colorido
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(135deg, #1a0b2e 0%, #3b1252 45%, #7a1c4b 100%);
        }
        .stApp,
        .stApp * {
            color: #ffffff !important;
        }
        .cinema-card {
            background: rgba(25, 12, 42, 0.78);
            border: 2px solid #ffb703;
            border-radius: 16px;
            padding: 24px;
            margin: 16px 0;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
        }
        .dica-box {
            background: rgba(255, 183, 3, 0.14);
            border-left: 5px solid #ffb703;
            border-radius: 8px;
            padding: 12px 16px;
            margin: 10px 0;
        }
        .badge-filme {
            display: inline-block;
            background: #e63946;
            color: #ffffff;
            font-weight: bold;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.85rem;
            margin-bottom: 10px;
        }
        div.stButton > button {
            border-radius: 10px;
            font-weight: 600;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

FILMES = [
    {
        "titulo": "Matrix",
        "opcoes": ["Matrix", "Blade Runner", "A Origem", "Ex Machina"],
        "dicas": [
            "Dica 1: O protagonista leva uma vida dupla como programador e hacker.",
            "Dica 2: Há uma escolha famosa entre duas pílulas de cores diferentes.",
            "Dica 3: As pessoas vivem conectadas a uma simulação criada por máquinas.",
        ],
    },
    {
        "titulo": "Toy Story",
        "opcoes": ["Shrek", "Toy Story", "Monstros S.A.", "Procurando Nemo"],
        "dicas": [
            "Dica 1: Foi o primeiro longa-metragem totalmente animado em computação gráfica.",
            "Dica 2: A história gira em torno de brinquedos que ganham vida quando humanos não estão por perto.",
            "Dica 3: Um caubói de pano e um patrulheiro espacial são os grandes protagonistas.",
        ],
    },
    {
        "titulo": "O Senhor dos Anéis: A Sociedade do Anel",
        "opcoes": [
            "Harry Potter e a Pedra Filosofal",
            "As Crônicas de Nárnia",
            "O Senhor dos Anéis: A Sociedade do Anel",
            "Duna",
        ],
        "dicas": [
            "Dica 1: A jornada começa no pacato Condado.",
            "Dica 2: Um grupo diverso se reúne para destruir um artefato maligno em um vulcão.",
            "Dica 3: Um hobbit, um mago cinzento e um anel com inscrição élfica marcam a trama.",
        ],
    },
    {
        "titulo": "Titanic",
        "opcoes": ["Titanic", "Pearl Harbor", "A Forma da Água", "Interestelar"],
        "dicas": [
            "Dica 1: Mistura romance fictício com um desastre marítimo histórico de 1912.",
            "Dica 2: Acontece a bordo de um transatlântico considerado 'inafundável'.",
            "Dica 3: Tem a icônica cena na proa do navio ao som de 'My Heart Will Go On'.",
        ],
    },
    {
        "titulo": "Jurassic Park",
        "opcoes": ["King Kong", "Jurassic Park", "Godzilla", "A Era do Gelo"],
        "dicas": [
            "Dica 1: Um parque temático em uma ilha isolada enfrenta uma falha geral de segurança.",
            "Dica 2: Cientistas recriam criaturas pré-históricas a partir de DNA preservado em âmbar.",
            "Dica 3: O Tiranossauro Rex e os Velociraptors roubam a cena sob direção de Spielberg.",
        ],
    },
    {
        "titulo": "Harry Potter e a Pedra Filosofal",
        "opcoes": [
            "Harry Potter e a Pedra Filosofal",
            "As Crônicas de Nárnia",
            "Percy Jackson e o Ladrão de Raios",
            "Animais Fantásticos e Onde Habitam",
        ],
        "dicas": [
            "Dica 1: Um menino descobre que é famoso no mundo da magia.",
            "Dica 2: Ele faz amizade com Rony e Hermione ao começar a estudar em Hogwarts.",
            "Dica 3: Uma pedra lendária e um professor chamado Hagrid são importantes na história.",
        ],
    },
    {
        "titulo": "Procurando Nemo",
        "opcoes": ["Procurando Nemo", "A Pequena Sereia", "Shark Tale", "Luca"],
        "dicas": [
            "Dica 1: Um pai atravessa o oceano para encontrar seu filho.",
            "Dica 2: A jornada conta com a ajuda de uma peixinha esquecida chamada Dory.",
            "Dica 3: Nemo é um pequeno peixe-palhaço que vive em um aquário.",
        ],
    },
    {
        "titulo": "O Rei Leão",
        "opcoes": ["Madagascar", "O Rei Leão", "Mogli: O Menino Lobo", "Irmão Urso"],
        "dicas": [
            "Dica 1: Um jovem herdeiro precisa encontrar seu lugar no ciclo da vida.",
            "Dica 2: Timão e Pumba ajudam o protagonista durante sua jornada.",
            "Dica 3: Simba retorna para enfrentar Scar e recuperar as Terras do Reino.",
        ],
    },
    {
        "titulo": "De Volta para o Futuro",
        "opcoes": [
            "Os Caça-Fantasmas",
            "De Volta para o Futuro",
            "O Exterminador do Futuro",
            "Bill & Ted: Uma Aventura Fantástica",
        ],
        "dicas": [
            "Dica 1: Um adolescente viaja no tempo em um carro modificado.",
            "Dica 2: O cientista Doc Brown constrói a máquina do tempo.",
            "Dica 3: Marty McFly precisa garantir que seus pais se conheçam no passado.",
        ],
    },
    {
        "titulo": "Vingadores: Ultimato",
        "opcoes": [
            "Vingadores: Ultimato",
            "Pantera Negra",
            "Guardiões da Galáxia",
            "Homem de Ferro",
        ],
        "dicas": [
            "Dica 1: Os heróis tentam reverter as consequências de um estalo que apagou metade da vida no universo.",
            "Dica 2: A equipe usa viagens no tempo para reunir as Joias do Infinito.",
            "Dica 3: Homem de Ferro, Capitão América e Thor participam da batalha final contra Thanos.",
        ],
    },
]

# Inicialização do estado da sessão
if "indice" not in st.session_state:
    st.session_state.indice = 0
    st.session_state.acertos = 0
    st.session_state.dicas_liberadas = 1  # Começa mostrando 1 dica; usuário pode pedir até 3
    st.session_state.respondido = False
    st.session_state.ultimo_feedback = None


def reiniciar_quiz():
    st.session_state.indice = 0
    st.session_state.acertos = 0
    st.session_state.dicas_liberadas = 1
    st.session_state.respondido = False
    st.session_state.ultimo_feedback = None


st.title("🎬 CineQuiz — Adivinhe o Filme!")
st.caption("Escolha quantas dicas quer ver (até 3 por rodada) e teste seus conhecimentos de cinema.")

total_filmes = len(FILMES)
idx = st.session_state.indice

# Tela final com porcentagem de acertos
if idx >= total_filmes:
    porcentagem = (st.session_state.acertos / total_filmes) * 100
    st.markdown('<div class="cinema-card">', unsafe_allow_html=True)
    st.subheader("🏆 Sessão Encerrada!")
    st.metric("Pontuação Final", f"{st.session_state.acertos} / {total_filmes}")
    st.metric("Aproveitamento", f"{porcentagem:.1f}%")
    st.progress(porcentagem / 100)

    if porcentagem == 100:
        st.success("Gabarito! Você é um verdadeiro crítico de cinema!")
    elif porcentagem >= 60:
        st.info("Mandou bem! Bom repertório de filmes.")
    else:
        st.warning("Boa tentativa! Que tal maratonar mais uns clássicos e jogar de novo?")

    if st.button("🔄 Jogar Novamente", type="primary"):
        reiniciar_quiz()
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

# Rodada atual
filme = FILMES[idx]
st.progress((idx + 1) / total_filmes, text=f"Filme {idx + 1} de {total_filmes}")

st.markdown('<div class="cinema-card">', unsafe_allow_html=True)
st.markdown('<span class="badge-filme">🍿 MODO CINEMA</span>', unsafe_allow_html=True)
st.subheader(f"Qual é o filme da rodada #{idx + 1}?")

# Controle para o usuário escolher quantas dicas revelar (1 a 3, uma por vez)
max_dicas = len(filme["dicas"])
limite_desejado = st.slider(
    "Quantas dicas você quer liberar nesta rodada?",
    min_value=1,
    max_value=max_dicas,
    value=st.session_state.dicas_liberadas,
    disabled=st.session_state.respondido,
    key=f"slider_dicas_{idx}",
)
st.session_state.dicas_liberadas = max(st.session_state.dicas_liberadas, limite_desejado)

col_dica, col_status = st.columns([2, 1])
with col_dica:
    if st.session_state.dicas_liberadas < max_dicas and not st.session_state.respondido:
        if st.button(f"💡 Ver próxima dica ({st.session_state.dicas_liberadas + 1}/{max_dicas})"):
            st.session_state.dicas_liberadas += 1
            st.rerun()
with col_status:
    st.write(f"**Dicas visíveis:** {st.session_state.dicas_liberadas}/{max_dicas}")

# Exibe as dicas liberadas até o momento
for i in range(st.session_state.dicas_liberadas):
    st.markdown(f'<div class="dica-box">{filme["dicas"][i]}</div>', unsafe_allow_html=True)

# Escolha da resposta
escolha = st.radio(
    "Selecione sua resposta:",
    filme["opcoes"],
    disabled=st.session_state.respondido,
    key=f"resposta_{idx}",
)

if not st.session_state.respondido:
    if st.button("✅ Confirmar Resposta", type="primary"):
        st.session_state.respondido = True
        if escolha == filme["titulo"]:
            st.session_state.acertos += 1
            st.session_state.ultimo_feedback = ("success", f"Acertou em cheio! O filme é **{filme['titulo']}**.")
        else:
            st.session_state.ultimo_feedback = ("error", f"Não foi dessa vez! A resposta certa era **{filme['titulo']}**.")
        st.rerun()

if st.session_state.ultimo_feedback:
    tipo, msg = st.session_state.ultimo_feedback
    if tipo == "success":
        st.success(msg)
    else:
        st.error(msg)

    rotulo_botao = "📊 Ver Resultado Final" if idx + 1 == total_filmes else "⏭️ Próximo Filme"
    if st.button(rotulo_botao, type="primary"):
        st.session_state.indice += 1
        st.session_state.dicas_liberadas = 1
        st.session_state.respondido = False
        st.session_state.ultimo_feedback = None
        st.rerun()

st.markdown("</div>", unsafe_allow_html=True)