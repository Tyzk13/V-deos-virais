"""E se você acordasse com 1 bilhão na conta?"""
from gerador.render import A, Pr, Cena, close, plano
from gerador.personagens import VOCE, VOCE_MOLETOM, figurante, politico

TITULO = "E se você acordasse com 1 bilhão na conta"
ARQUIVO = "bilhao_na_conta"
TEMA = "dinheiro"
GANCHO = "e_se_voce"
HUMOR, BPM = "alegre", 108
LEGENDA_POST = ("E se você acordasse com 1 bilhão na conta? 💸 O final ninguém espera... "
                "#ese #dinheiro #bilionario #animação #historia #humor #fy #viral")

V = VOCE_MOLETOM

CENAS = [
    Cena("E se você acordasse com um bilhão de reais na conta?", "raios_verde",
         [Pr("dinheiro", 540, 900, 1.6, anim="pulsar"), A(V, 540, 1950, 1.5, "choque", fala=True)],
         cam=close(540, 1950, 1.5, 1.15, 1.3, 220), fx=["flash", "soco"], sfx=["boom"],
         destaque=["bilhão", "conta"]),

    Cena("Era uma segunda-feira normal. Você abriu o app do banco só pra ver se dava pra pagar o pastel.", "quarto",
         [A(V, 540, 1990, 1.3, "neutro", "segurando"),
          Pr("celular", 540, 1890, 0.6, texto="Saldo:\nR$ 3,50", tam=50)],
         cam=plano(1.0, 1.15, y=1050), sfx=[("plim", 1.2)], destaque=["segunda-feira", "pastel"]),

    Cena("Mas o saldo era outro. Um. Bilhão. De reais.", "quarto",
         [Pr("celular", 540, 1300, 1.4, texto="Saldo:\nR$ 1\nBILHÃO", tam=60),
          A(V, 540, 2050, 1.0, "choque", anim="tremer")],
         voz="Mas o saldo era outro. Um. Bilhão. De reais.",
         cam=plano(1.0, 1.25, y=1100), fx=["tremor", "soco"], sfx=["boom", ("ding", 1.5)],
         destaque=["um", "bilhão"]),

    Cena("Você piscou três vezes, atualizou o app dez vezes… e o dinheiro continuava lá.", "quarto",
         [A(V, 540, 1990, 1.35, "desconfiado", "segurando", troca=[(2.2, {"expr": "apaixonado"})]),
          Pr("celular", 540, 1890, 0.6, texto="R$\n1 BI", tam=60, entra=0.3)],
         cam=close(540, 1990, 1.35, 1.0, 1.2, 140), sfx=[("pop", 0.6), ("pop", 1.2), ("ding", 2.2)],
         destaque=["três", "dez", "continuava"]),

    Cena("Primeira decisão de bilionário: pedir comida. De todos os restaurantes. Ao mesmo tempo.", "paulista",
         [A(figurante(i), -120 + i * 280, 1990, 0.9, "sorriso", "segurando", anim="andar",
            para=(120 + i * 250, 1990), flip=True) for i in range(4)] +
         [Pr("pastel", 260, 1640, 0.8, entra=1.0), Pr("miojo", 820, 1600, 0.8, entra=1.6)],
         cam=plano(1.0, 1.1, y=1100), sfx=[("whoosh", 0.4), ("plim", 1.0), ("plim", 1.6)],
         destaque=["bilionário", "comida", "todos"]),

    Cena("Depois você comprou um carro. Depois outro. Depois a concessionária inteira.", "rua",
         [Pr("carro", 250, 1820, 0.9, cor=(220, 40, 50)), Pr("carro", 800, 1900, 0.9, cor=(250, 200, 40), flip=True, entra=1.2),
          A(V, 540, 1990, 1.1, "convencido", "cintura")],
         cam=plano(1.0, 1.12, y=1050), fx=["soco"], sfx=[("ding", 0.5), ("ding", 1.2), ("boom", 2.4)],
         destaque=["carro", "inteira"]),

    Cena("Seu grupo da família, que tava parado desde 2019, voltou à vida.", "quarto",
         [A(V, 540, 1990, 1.3, "desconfiado", "segurando"),
          Pr("celular", 540, 1890, 0.6, texto="Família\n87 novas\nmensagens", tam=40)],
         voz="Seu grupo da família, que tava parado desde dois mil e dezenove, voltou à vida.",
         cam=plano(1.0, 1.15, y=1050), sfx=[("plim", 0.3), ("plim", 0.6), ("plim", 0.9), ("plim", 1.2)],
         destaque=["família", "vida"]),

    Cena("Até aquele primo que nunca te devolveu os vinte reais apareceu com um presente.", "paulista",
         [A(figurante(3), 360, 1990, 1.2, "sorriso", "segurando", fala=True),
          Pr("balao", 700, 1150, 0.8, texto="Saudades,\nprimo!", tam=64, cauda="esq"),
          A(V, 860, 1990, 1.1, "desconfiado", flip=True)],
         cam=plano(1.0, 1.12, y=1100), sfx=[("risada", 2.2)], destaque=["primo", "vinte", "presente"]),

    Cena("Você virou notícia no Brasil inteiro.", "tv",
         [Pr("tv", 540, 1080, 1.05, texto="URGENTE\nNOVO BILIONÁRIO", tam=80, cor=(200, 40, 40)),
          A(figurante(0), 180, 1990, 1.0, "choque"), A(figurante(2), 900, 1990, 1.0, "choque", flip=True)],
         cam=plano(1.0, 1.1, y=1100), fx=["flash"], sfx=["boom"], destaque=["notícia", "brasil"]),

    Cena("Mas tinha uma coisa estranha. Em nenhum momento o dinheiro diminuía.", "quarto_noite",
         [A(V, 540, 1990, 1.35, "pensando", "segurando"),
          Pr("celular", 540, 1890, 0.6, texto="Saldo:\nR$ 1 BI", tam=50, cor=(20, 20, 30))],
         cam=close(540, 1990, 1.35, 1.0, 1.2, 140), sfx=["suspense"], destaque=["estranha", "diminuía"]),

    Cena("Você gastou cem milhões. E o saldo continuava: um bilhão.", "cofre",
         [Pr("dinheiro", 540, 1500, 1.4, anim="pulsar"), A(V, 540, 2000, 1.1, "desconfiado")],
         cam=plano(1.0, 1.15, y=1100), fx=["soco"], sfx=[("ding", 1.8)], destaque=["cem", "milhões", "continuava"]),

    Cena("Até que às três da manhã… o telefone tocou.", "quarto_noite",
         [A(V, 540, 1990, 1.3, "medo", "segurando", anim="tremer"),
          Pr("celular", 540, 1890, 0.6, texto="CHAMADA\nBANCO", tam=46, cor=(20, 20, 30))],
         voz="Até que às três da manhã… o telefone tocou.",
         cam=plano(1.0, 1.18, y=1050), fx=["escuro"], sfx=["suspense", ("plim", 1.4)], destaque=["três", "telefone"]),

    Cena("Era o gerente do banco. Com uma voz muito calma.", "gabinete",
         [A(politico(1), 540, 1950, 1.45, "sorriso", "cintura", fala=True)],
         cam=close(540, 1950, 1.45, 1.1, 1.3), sfx=["suspense"], destaque=["gerente", "calma"]),

    Cena("Senhor, houve um pequeno erro no sistema.", "gabinete",
         [A(politico(1), 540, 1950, 1.55, "sorriso", "apontando", fala=True)],
         cam=close(540, 1950, 1.55, 1.2, 1.4), fx=["soco"], sfx=["boom"], destaque=["erro", "sistema"]),

    Cena("O bilhão não era seu. Era uma dívida.", "escuro",
         [Pr("tv", 540, 1250, 1.1, texto="SALDO:\n- R$ 1 BI", tam=110, cor=(30, 0, 5), cor_texto=(255, 50, 60))],
         cam=plano(1.05, 1.25), fx=["glitch", "vermelho", "soco", "tremor"], sfx=["boom", "glitch"],
         destaque=["dívida"], min_dur=2.2),

    Cena("E você já tinha gasto cem milhões.", "quarto_noite",
         [A(V, 540, 1900, 1.55, "chorando", anim="tremer")],
         cam=close(540, 1900, 1.55, 1.1, 1.45), sfx=[("risada", 1.4)], destaque=["cem", "milhões"]),

    Cena("Agora o primo quer os vinte reais dele de volta.", "paulista",
         [A(figurante(3), 540, 1950, 1.45, "convencido", "apontando", fala=True)],
         cam=close(540, 1950, 1.45, 1.1, 1.3, 200), fx=["soco"], sfx=["ding"], destaque=["primo", "vinte"]),

    Cena("Comenta aí: o que você compraria primeiro com um bilhão?", "raios_laranja",
         [Pr("dinheiro", 540, 900, 1.3, anim="pulsar"), A(V, 540, 1950, 1.4, "sorriso", "apontando", fala=True)],
         cam=close(540, 1950, 1.4, 1.1, 1.25, 230), sfx=["ding"], destaque=["comenta", "primeiro", "bilhão"],
         extra=1.2),
]
