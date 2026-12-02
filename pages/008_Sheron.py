
import random
import streamlit as st

st.set_page_config(
    page_title="POP QUIZ - Divas Edition",
    page_icon="💅",
    layout="centered"
)

# ==============================
# BANCO DE PERGUNTAS
# ==============================

PERGUNTAS = [
    {
        "pergunta": "Qual álbum de Billie Eilish contém a música bad guy?",
        "opcoes": [
            "Happier Than Ever",
            "WHEN WE ALL FALL ASLEEP, WHERE DO WE GO?",
            "Hit Me Hard and Soft",
            "Don't Smile at Me"
        ],
        "resposta": "WHEN WE ALL FALL ASLEEP, WHERE DO WE GO?"
    },
    {
        "pergunta": "Qual é o nome verdadeiro de Anitta?",
        "opcoes": [
            "Larissa de Macedo Machado",
            "Marina Sena",
            "Larissa Manoela",
            "Ludmilla Oliveira"
        ],
        "resposta": "Larissa de Macedo Machado"
    },
    {
        "pergunta": "Quais são as integrantes da dupla ANAVITÓRIA?",
        "opcoes": [
            "Ana Caetano e Vitória Falcão",
            "Ana Clara e Vitória Mendes",
            "Ana Carolina e Vitória Silva",
            "Ana Júlia e Vitória Costa"
        ],
        "resposta": "Ana Caetano e Vitória Falcão"
    },
    {
        "pergunta": "Quem lançou o álbum Lemonade?",
        "opcoes": ["Rihanna", "Beyoncé", "Adele", "Shakira"],
        "resposta": "Beyoncé"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Midnights?",
        "opcoes": ["Taylor Swift", "Ariana Grande", "Dua Lipa", "Miley Cyrus"],
        "resposta": "Taylor Swift"
    },
    {
        "pergunta": "Qual é o nome verdadeiro de Lady Gaga?",
        "opcoes": [
            "Stefani Germanotta",
            "Robyn Fenty",
            "Katheryn Hudson",
            "Onika Maraj"
        ],
        "resposta": "Stefani Germanotta"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Escândalo Íntimo?",
        "opcoes": ["Anitta", "Luísa Sonza", "Pabllo Vittar", "IZA"],
        "resposta": "Luísa Sonza"
    },
    {
        "pergunta": "Qual é o nome do irmão de Billie Eilish e seu principal colaborador musical?",
        "opcoes": [
            "Finneas O'Connell",
            "Harry Styles",
            "Jack Antonoff",
            "Shawn Mendes"
        ],
        "resposta": "Finneas O'Connell"
    },
    {
        "pergunta": "Qual cantora é conhecida como Rainha do Axé?",
        "opcoes": [
            "Claudia Leitte",
            "Ivete Sangalo",
            "Daniela Mercury",
            "Wanessa Camargo"
        ],
        "resposta": "Ivete Sangalo"
    },
    {
        "pergunta": "Quem lançou o álbum Future Nostalgia?",
        "opcoes": ["Dua Lipa", "Ariana Grande", "Katy Perry", "Miley Cyrus"],
        "resposta": "Dua Lipa"
    },
    {
        "pergunta": "Qual é a cidade de origem da dupla ANAVITÓRIA?",
        "opcoes": ["Palmas", "São Paulo", "Goiânia", "Curitiba"],
        "resposta": "Palmas"
    },
    {
        "pergunta": "Quem canta a música Flowers?",
        "opcoes": ["Selena Gomez", "Miley Cyrus", "Demi Lovato", "Adele"],
        "resposta": "Miley Cyrus"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Batidão Tropical?",
        "opcoes": ["Pabllo Vittar", "Ludmilla", "Anitta", "IZA"],
        "resposta": "Pabllo Vittar"
    },
    {
        "pergunta": "Qual cantora lançou a música Pesadão?",
        "opcoes": ["IZA", "Anitta", "Ludmilla", "Gloria Groove"],
        "resposta": "IZA"
    },
    {
        "pergunta": "Qual é o nome verdadeiro de Rihanna?",
        "opcoes": [
            "Robyn Rihanna Fenty",
            "Amala Dlamini",
            "Melissa Elliott",
            "Alicia Keys"
        ],
        "resposta": "Robyn Rihanna Fenty"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Hit Me Hard and Soft?",
        "opcoes": [
            "Billie Eilish",
            "Taylor Swift",
            "Lorde",
            "Sabrina Carpenter"
        ],
        "resposta": "Billie Eilish"
    },
    {
        "pergunta": "Com qual cantor ANAVITÓRIA gravou Trevo (Tu)?",
        "opcoes": ["Tiago Iorc", "Nando Reis", "Vitor Kley", "Jão"],
        "resposta": "Tiago Iorc"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Chromatica?",
        "opcoes": ["Lady Gaga", "Rihanna", "Katy Perry", "Beyoncé"],
        "resposta": "Lady Gaga"
    },
    {
        "pergunta": "Qual é o nome verdadeiro de Ludmilla?",
        "opcoes": [
            "Ludmila Oliveira da Silva",
            "Larissa Machado",
            "Ludmilla Costa",
            "Luísa Gerloff"
        ],
        "resposta": "Ludmila Oliveira da Silva"
    },
    {
        "pergunta": "Qual cantora lançou o álbum 1989?",
        "opcoes": ["Taylor Swift", "Katy Perry", "Ariana Grande", "Selena Gomez"],
        "resposta": "Taylor Swift"
    },
    {
        "pergunta": "Qual cantora é conhecida pelo hit Umbrella?",
        "opcoes": ["Rihanna", "Beyoncé", "Shakira", "Adele"],
        "resposta": "Rihanna"
    },
    {
        "pergunta": "Qual cantora brasileira lançou o álbum Afrodhit?",
        "opcoes": ["IZA", "Ludmilla", "Anitta", "Pabllo Vittar"],
        "resposta": "IZA"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Eternal Sunshine?",
        "opcoes": ["Ariana Grande", "Dua Lipa", "Selena Gomez", "Billie Eilish"],
        "resposta": "Ariana Grande"
    },
    {
        "pergunta": "Qual cantora lançou a música Maldivas?",
        "opcoes": ["Ludmilla", "Anitta", "IZA", "Luísa Sonza"],
        "resposta": "Ludmilla"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Short n' Sweet?",
        "opcoes": [
            "Sabrina Carpenter",
            "Olivia Rodrigo",
            "Dua Lipa",
            "Tate McRae"
        ],
        "resposta": "Sabrina Carpenter"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Brat?",
        "opcoes": ["Charli XCX", "Lorde", "Billie Eilish", "Kesha"],
        "resposta": "Charli XCX"
    },
    {
        "pergunta": "Qual dupla lançou a música Fica?",
        "opcoes": [
            "ANAVITÓRIA",
            "Maiara e Maraisa",
            "Simone e Simaria",
            "As Baías"
        ],
        "resposta": "ANAVITÓRIA"
    },
    {
        "pergunta": "Qual cantora lançou o álbum Doce 22?",
        "opcoes": ["Luísa Sonza", "Ludmilla", "IZA", "Pabllo Vittar"],
        "resposta": "Luísa Sonza"
    },
    {
        "pergunta": "Qual cantora lançou a música Waka Waka?",
        "opcoes": ["Shakira", "Rihanna", "Beyoncé", "Jennifer Lopez"],
        "resposta": "Shakira"
    },
    {
        "pergunta": "Qual cantora lançou o álbum The Fame?",
        "opcoes": ["Lady Gaga", "Madonna", "Katy Perry", "Britney Spears"],
        "resposta": "Lady Gaga"
    }
]

# ==============================
# ESTILO VISUAL
# ==============================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(145deg, #16051f, #421044, #190b35);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 900;
    color: #ff69cf;
}

.subtitle {
    text-align: center;
    color: #e7b6ff;
    font-size: 18px;
}

.question-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.2);
    padding: 25px;
    border-radius: 20px;
    margin: 20px 0;
}

@keyframes shakeError {
    0%, 100% { transform: translateX(0); }
    20% { transform: translateX(-10px); }
    40% { transform: translateX(10px); }
    60% { transform: translateX(-7px); }
    80% { transform: translateX(7px); }
}

@keyframes redPulse {
    0% {
        background-color: rgba(255, 40, 80, 0.35);
        box-shadow: 0 0 25px rgba(255, 40, 80, 0.55);
    }
    100% {
        background-color: rgba(255, 255, 255, 0.08);
        box-shadow: none;
    }
}

.error-shake {
    animation: shakeError 0.45s ease-in-out, redPulse 1.1s ease-out;
    border-color: rgba(255, 75, 110, 0.75) !important;
}

.stButton button {
    background: linear-gradient(90deg, #ff3eae, #a855f7);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    min-height: 45px;
    width: 100%;
}

.stButton button:hover {
    background: #ff69cf;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ==============================
# INICIALIZAÇÃO
# ==============================

if "iniciado" not in st.session_state:
    st.session_state.iniciado = False

if "finalizado" not in st.session_state:
    st.session_state.finalizado = False

if "pontos" not in st.session_state:
    st.session_state.pontos = 0

if "indice" not in st.session_state:
    st.session_state.indice = 0

if "respondida" not in st.session_state:
    st.session_state.respondida = False

if "historico" not in st.session_state:
    st.session_state.historico = []

if "perguntas" not in st.session_state:
    st.session_state.perguntas = []

# ==============================
# TELA INICIAL
# ==============================

st.markdown(
    '<div class="main-title">💅 POP QUIZ</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">THE ULTIMATE DIVA EDITION ✨</div>',
    unsafe_allow_html=True
)

st.write("")

if not st.session_state.iniciado:

    st.markdown("### 🎤 Você conhece mesmo o mundo pop?")
    st.write(
        "Prepare-se para perguntas sobre divas nacionais "
        "e internacionais. Todas misturadas!"
    )

    st.write(f"💖 {len(PERGUNTAS)} perguntas")
    st.write("🌎 Brasil e mundo")
    st.write("⭐ 10 pontos por acerto")
    st.write("🎲 Perguntas e alternativas embaralhadas")

    if st.button("COMEÇAR O QUIZ 💋"):
        rodada = []
        for item in random.sample(PERGUNTAS, len(PERGUNTAS)):
            opcoes_embaralhadas = random.sample(item["opcoes"], len(item["opcoes"]))
            rodada.append({
                "pergunta": item["pergunta"],
                "opcoes": opcoes_embaralhadas,
                "resposta": item["resposta"]
            })
        st.session_state.perguntas = rodada
        st.session_state.iniciado = True
        st.rerun()

# ==============================
# JOGO
# ==============================

elif not st.session_state.finalizado:

    indice = st.session_state.indice
    pergunta = st.session_state.perguntas[indice]

    st.progress((indice + 1) / len(st.session_state.perguntas))

    col1, col2 = st.columns(2)
    col1.metric("⭐ Pontos", st.session_state.pontos)
    col2.metric("🎤 Pergunta", f"{indice + 1}/{len(st.session_state.perguntas)}")

    if not st.session_state.respondida:
        st.markdown(
            f'<div class="question-card">'
            f'<h3>💖 {pergunta["pergunta"]}</h3>'
            f'</div>',
            unsafe_allow_html=True
        )

        resposta = st.radio(
            "Escolha sua resposta:",
            pergunta["opcoes"],
            index=None,
            key=f"resposta_{indice}"
        )

        if st.button("CONFIRMAR RESPOSTA ✨"):
            if resposta is None:
                st.warning("Escolha uma alternativa!")
            else:
                correta = resposta == pergunta["resposta"]
                st.session_state.respondida = True
                st.session_state.historico.append({
                    "pergunta": pergunta["pergunta"],
                    "resposta": resposta,
                    "correta_resposta": pergunta["resposta"],
                    "correta": correta
                })
                if correta:
                    st.session_state.pontos += 10
                st.rerun()

    else:
        ultima = st.session_state.historico[-1]

        st.radio(
            "Sua resposta:",
            pergunta["opcoes"],
            index=pergunta["opcoes"].index(ultima["resposta"]),
            key=f"resposta_{indice}",
            disabled=True
        )

        if ultima["correta"]:
            st.markdown(
                f'<div class="question-card">'
                f'<h3>💖 {pergunta["pergunta"]}</h3>'
                f'</div>',
                unsafe_allow_html=True
            )
            st.success("ARRASOU, DIVA! 💅 Resposta correta!")
        else:
            st.markdown(
                f'<div class="question-card error-shake">'
                f'<h3>💔 {pergunta["pergunta"]}</h3>'
                f'</div>',
                unsafe_allow_html=True
            )
            st.toast("Eita! Essa escapou 💔", icon="❌")
            st.error(f"OPS! A resposta correta era: {pergunta['resposta']}")

        if st.button("PRÓXIMA PERGUNTA ➡️"):
            st.session_state.indice += 1
            st.session_state.respondida = False

            if st.session_state.indice >= len(st.session_state.perguntas):
                st.session_state.finalizado = True

            st.rerun()

# ==============================
# RESULTADO FINAL
# ==============================

else:

    total = len(st.session_state.perguntas)
    percentual = (st.session_state.pontos / (total * 10)) * 100

    st.balloons()

    st.markdown("## 👑 FIM DO QUIZ!")

    st.metric("Pontuação final", f"{st.session_state.pontos}/{total * 10}")
    st.progress(percentual / 100)
    st.subheader(f"Você acertou {percentual:.0f}%!")

    if percentual == 100:
        st.success("VOCÊ É A PRÓPRIA ENCICLOPÉDIA POP! 👑")
    elif percentual >= 80:
        st.success("UMA VERDADEIRA DIVA DO POP! 💖")
    elif percentual >= 60:
        st.info("Você conhece muito do mundo pop! ✨")
    elif percentual >= 40:
        st.warning("Você precisa ouvir mais umas divas! 🎧")
    else:
        st.error("Amiga, precisamos atualizar essa playlist! 😂")

    st.markdown("### 📋 Seu desempenho")

    for item in st.session_state.historico:
        if item["correta"]:
            st.write("✅", item["pergunta"])
        else:
            st.write("❌", item["pergunta"])
            st.caption(
                f"Sua resposta: {item['resposta']} | "
                f"Correta: {item['correta_resposta']}"
            )

    if st.button("JOGAR NOVAMENTE 🔄"):
        for chave in list(st.session_state.keys()):
            del st.session_state[chave]
        st.rerun()

st.markdown("---")
st.markdown(
    "<center>💖 POP QUIZ — DIVAS EDITION 💖</center>",
    unsafe_allow_html=True
)