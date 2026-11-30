"""E se você ficasse invisível por um dia?"""
from gerador.render import A, Pr, Cena, close, plano
from gerador.personagens import VOCE, figurante, politico

TITULO = "E se você ficasse invisível por um dia"
ARQUIVO = "invisivel_um_dia"
TEMA = "superpoder"
GANCHO = "e_se_voce"
HUMOR, BPM = "alegre", 112
LEGENDA_POST = ("E se você ficasse invisível por um dia? 👻 Espera o final... "
                "#ese #superpoder #invisivel #animação #historia #humor #fy #viral")

V = VOCE

CENAS = [
    Cena("E se você ficasse invisível por um dia inteiro?", "raios_azul",
         [Pr("estrelas", 540, 1300, 1.4), A(V, 540, 1950, 1.5, "choque", "bracos_cima", fala=True)],
         cam=close(540, 1950, 1.5, 1.15, 1.3, 220), fx=["flash", "soco"], sfx=["boom"],
         destaque=["invisível", "inteiro"]),

    Cena("Você acordou, foi escovar os dentes… e o espelho estava vazio.", "quarto",
         [Pr("tv", 540, 1150, 1.0, texto="", cor=(200, 225, 240)),
          Pr("simbolo", 540, 1150, 1.0, txt="?", entra=1.6)],
         cam=plano(1.0, 1.15, y=1050), sfx=[("suspense", 1.4)], destaque=["espelho", "vazio"]),

    Cena("Nenhum braço. Nenhuma perna. Nem o cabelo que você tinha acabado de pentear.", "quarto",
         [Pr("simbolo", 300, 1100, 0.9, txt="?"), Pr("simbolo", 780, 1000, 0.8, txt="!", entra=1.2)],
         cam=plano(1.0, 1.12, y=1050), fx=["soco"], sfx=[("pop", 0.4), ("pop", 1.2), ("boom", 2.6)],
         destaque=["braço", "perna", "cabelo"]),

    Cena("Primeira coisa que você fez: chegar atrasado na escola. E ninguém percebeu.", "escola",
         [A(figurante(1), 300, 1990, 1.0, "neutro", look=-6), A(figurante(4), 780, 1990, 1.0, "dormindo", flip=True),
          Pr("relogio", 540, 900, 0.9)],
         cam=plano(1.0, 1.12, y=1100), sfx=[("ding", 2.2)], destaque=["atrasado", "ninguém"]),

    Cena("Na hora da prova, você deu uma voltinha… e passou pela mesa do professor.", "escola",
         [A(politico(0), 400, 1950, 1.3, "desconfiado", "cintura", look=10),
          Pr("placa", 850, 1500, 0.55, texto="GABARITO", tam=72)],
         cam=close(540, 1950, 1.3, 1.0, 1.15, 120), sfx=["suspense"], destaque=["prova", "professor"]),

    Cena("Tirou dez. Pela primeira vez na vida.", "raios_verde",
         [Pr("texto", 540, 1000, 1.0, txt="10", tam=300, anim="pulsar")],
         cam=plano(1.0, 1.15), fx=["flash", "soco"], sfx=["boom", ("ding", 0.8)], destaque=["dez", "vida"]),

    Cena("Depois você foi na feira e comeu um pastel de cada sabor. De graça.", "feira",
         [A(figurante(2), 540, 1990, 1.2, "choque", "segurando"),
          Pr("pastel", 300, 1650, 0.8, anim="flutuar", entra=0.8), Pr("pastel", 780, 1600, 0.8, anim="flutuar", entra=1.6)],
         cam=plano(1.0, 1.12, y=1100), sfx=[("pop", 0.8), ("pop", 1.6), ("risada", 2.6)],
         destaque=["pastel", "sabor", "graça"]),

    Cena("O pasteleiro viu os pastéis voando sozinhos e jurou que a feira era assombrada.", "feira",
         [A(figurante(2), 540, 1950, 1.45, "medo", anim="tremer", fala=True),
          Pr("pastel", 540, 1300, 0.9, anim="flutuar")],
         cam=close(540, 1950, 1.45, 1.1, 1.3), fx=["tremor"], sfx=["suspense"], destaque=["voando", "assombrada"]),

    Cena("Virou notícia no Brasil inteiro.", "tv",
         [Pr("tv", 540, 1080, 1.05, texto="URGENTE\nPASTEL FANTASMA", tam=78, cor=(200, 40, 40)),
          A(figurante(0), 180, 1990, 1.0, "choque"), A(figurante(3), 900, 1990, 1.0, "medo", flip=True)],
         cam=plano(1.0, 1.1, y=1100), fx=["flash"], sfx=["boom"], destaque=["notícia", "brasil"]),

    Cena("Aí você teve a melhor ideia do dia: entrar no cofre do banco. Só pra olhar.", "cofre",
         [Pr("dinheiro", 540, 1550, 1.3, anim="pulsar")],
         cam=plano(1.0, 1.15, y=1100), sfx=["suspense", ("ding", 2.4)], destaque=["cofre", "olhar"]),

    Cena("Mas quando você ia sair… a porta fechou.", "cofre",
         [Pr("dinheiro", 540, 1550, 1.3)],
         cam=plano(1.05, 1.25, y=1000), fx=["tremor", "soco", "escuro"], sfx=["boom"], destaque=["porta", "fechou"]),

    Cena("E ali dentro tinha uma placa: abre só na segunda-feira.", "cofre",
         [Pr("placa", 540, 1300, 1.0, texto="ABRE SÓ NA\nSEGUNDA", tam=70)],
         cam=plano(1.0, 1.2, y=1100), sfx=[("risada", 1.8)], destaque=["placa", "segunda-feira"]),

    Cena("Você esperou. Uma hora. Duas. A fome bateu.", "cofre",
         [Pr("relogio", 540, 1100, 1.1), Pr("dinheiro", 540, 1700, 1.0)],
         cam=plano(1.0, 1.12, y=1100), sfx=[("ding", 1.0), ("ding", 2.0)], destaque=["hora", "fome"]),

    Cena("E à meia-noite… o efeito passou.", "escuro",
         [A(V, 540, 1950, 1.5, "choque", entra=1.2)],
         voz="E à meia-noite… o efeito passou.",
         cam=close(540, 1950, 1.5, 1.1, 1.35), fx=["flash", "soco"], sfx=["suspense", ("boom", 1.2)],
         destaque=["meia-noite", "passou"]),

    Cena("Você voltou a ser visível. Sozinho. Dentro de um cofre. Cheio de dinheiro.", "cofre",
         [Pr("dinheiro", 540, 1600, 1.2), A(V, 540, 1990, 1.2, "medo", anim="tremer")],
         cam=plano(1.0, 1.15, y=1100), fx=["tremor"], destaque=["visível", "cofre", "dinheiro"]),

    Cena("Na segunda de manhã, a porta abriu. E o gerente estava lá.", "cofre",
         [A(politico(1), 300, 1990, 1.2, "raiva", "apontando", fala=True),
          A(V, 800, 1990, 1.1, "sorriso", "acenando", flip=True)],
         cam=plano(1.0, 1.12, y=1100), fx=["soco"], sfx=["boom"], destaque=["segunda", "gerente"]),

    Cena("Sua única frase foi: eu só vim olhar.", "raios_laranja",
         [A(V, 540, 1900, 1.55, "sorriso", "acenando", fala=True)],
         cam=close(540, 1900, 1.55, 1.15, 1.4), sfx=[("risada", 1.6)], destaque=["só", "olhar"]),

    Cena("Comenta aí: se você ficasse invisível, qual seria a primeira coisa que faria?", "raios_azul",
         [A(V, 540, 1950, 1.4, "convencido", "apontando", fala=True)],
         cam=close(540, 1950, 1.4, 1.1, 1.25, 230), sfx=["ding"], destaque=["comenta", "invisível", "primeira"],
         extra=1.2),
]
