#!/usr/bin/env python3
"""Hola Mundo - saudacoes em varios idiomas + mini quiz.

Mostra como dizer "ola" e "obrigado" em varios idiomas e faz um
mini quiz de demonstracao (com respostas de exemplo, sem travar
esperando teclado).

Uso:
    python3 hola_mundo.py           # demonstracao
    python3 hola_mundo.py --teste   # testes automaticos
"""
import random
import sys

# idioma: (ola, obrigado, como se le o "ola" mais ou menos)
SAUDACOES = {
    "Portugues": ("Ola", "Obrigado", "o-LA"),
    "Espanhol": ("Hola", "Gracias", "O-la"),
    "Ingles": ("Hello", "Thank you", "re-LOU"),
    "Frances": ("Bonjour", "Merci", "bon-JUR"),
    "Alemao": ("Hallo", "Danke", "RA-lo"),
    "Italiano": ("Ciao", "Grazie", "TCHAU"),
    "Japones": ("Konnichiwa", "Arigato", "ko-ni-tchi-UÁ"),
    "Coreano": ("Annyeong", "Gamsahamnida", "an-NION"),
    "Arabe": ("Marhaba", "Shukran", "MAR-ra-ba"),
    "Russo": ("Privet", "Spasibo", "pri-VIET"),
}


def listar_saudacoes():
    linhas = [f"{'Idioma':<12} {'Ola':<14} {'Obrigado':<14} Pronuncia"]
    for idioma, (ola, obrigado, pronuncia) in SAUDACOES.items():
        linhas.append(f"{idioma:<12} {ola:<14} {obrigado:<14} {pronuncia}")
    return "\n".join(linhas)


def gerar_pergunta(rng):
    """Monta uma pergunta do quiz: 'Como se diz ola em X?' com 3 opcoes."""
    idioma = rng.choice(list(SAUDACOES))
    certa = SAUDACOES[idioma][0]
    erradas = rng.sample(
        [v[0] for k, v in SAUDACOES.items() if k != idioma], 2)
    opcoes = erradas + [certa]
    rng.shuffle(opcoes)
    return idioma, opcoes, opcoes.index(certa)


def quiz_demo(semente=47, perguntas=3):
    """Quiz em modo demo: responde com escolhas de exemplo e da o placar."""
    rng = random.Random(semente)
    acertos = 0
    linhas = []
    for numero in range(1, perguntas + 1):
        idioma, opcoes, indice_certo = gerar_pergunta(rng)
        # resposta de exemplo: acerta as duas primeiras, erra a ultima
        escolha = indice_certo if numero < perguntas else (indice_certo + 1) % 3
        acertou = escolha == indice_certo
        acertos += acertou
        linhas.append(f"Pergunta {numero}: como se diz 'ola' em {idioma}?")
        for i, opcao in enumerate(opcoes):
            marca = " <- resposta" if i == escolha else ""
            linhas.append(f"   {i + 1}) {opcao}{marca}")
        linhas.append("   Acertou!" if acertou
                      else f"   Errou - o certo e {opcoes[indice_certo]}.")
    linhas.append(f"Placar da demo: {acertos} de {perguntas} acertos.")
    return "\n".join(linhas), acertos


def teste():
    assert len(SAUDACOES) == 10
    assert SAUDACOES["Espanhol"][0] == "Hola"
    assert SAUDACOES["Portugues"][1] == "Obrigado"
    rng = random.Random(1)
    idioma, opcoes, indice = gerar_pergunta(rng)
    assert opcoes[indice] == SAUDACOES[idioma][0]
    assert len(set(opcoes)) == 3
    texto, acertos = quiz_demo()
    assert acertos == 2 and "Placar" in texto
    assert "Hola" in listar_saudacoes()
    print("OK - hola_mundo.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        print("=== Hola Mundo: saudacoes pelo mundo ===")
        print(listar_saudacoes())
        print()
        print("=== Mini quiz de idiomas (demo) ===")
        print(quiz_demo()[0])
