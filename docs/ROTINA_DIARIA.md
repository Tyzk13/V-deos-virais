# Rotina diária: 2 vídeos novos por dia útil

Esta é a receita que a tarefa agendada segue toda manhã de segunda a sexta.
O Claude gera os vídeos e o dono do canal posta.
Os números de cada post voltam para `desempenho/metricas.csv`, e é deles que sai a escolha dos próximos vídeos.

**Branch de trabalho:** `ccr-63874319-w6m1lr`. Todo o estado (roteiros, métricas, pauta, agenda) fica nela.

## Passo a passo (para o Claude)

1. **Preparar**
   - `git fetch origin ccr-63874319-w6m1lr && git checkout -B ccr-63874319-w6m1lr FETCH_HEAD`
   - Se `vozes/pt-br-edresson-low.onnx` não existir: `pip install -q piper-tts numpy pillow librosa`, depois
     `mkdir -p vozes && cd vozes && curl -sSLO https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-pt-br-edresson-low.tar.gz && tar xzf voice-pt-br-edresson-low.tar.gz && cd ..`
2. **Aprender com os números**
   - `python3 -I scripts/analisar_desempenho.py --proximas 2` atualiza `desempenho/RELATORIO.md` e imprime as 2 ideias escolhidas.
   - Leia o relatório. Se houver vídeo com nota, abra o roteiro do 1º colocado e copie o que funcionou:
     o tipo de gancho da 1ª cena, a duração e o ritmo, o tipo de reviravolta e a pergunta final.
   - Se um tema ou formato novo apareceu forte (por exemplo, um personagem que viralizou), crie ideias parecidas em
     `pauta/ideias.csv`. O banco precisa ter sempre umas 15 ideias `livre`.
3. **Escrever os 2 roteiros**, em `roteiros/<arquivo>.py`, no mesmo formato dos existentes, com `TEMA` e `GANCHO`
   iguais aos da ideia. Regras que valem para todos:
   - Cena 1 = a pergunta "E se…", com `fx=["flash", "soco"]` e `sfx=["boom"]`. Gancho em menos de 2 s.
   - 16 a 22 cenas e 70 a 120 s no total (o TikTok favorece vídeos com mais de 1 min).
   - Uma escalada (cada cena piora ou surpreende mais), uma reviravolta nas últimas 3 cenas e uma última cena
     "Comenta aí: …" com uma pergunta fácil de responder.
   - Humor brasileiro do dia a dia (pastel, grupo da família, segunda-feira, primo). Nada de política partidária
     real, marcas ou pessoas reais. Palavrões e violência ficam de fora, e palavra sensível vai `[[censurada]]`.
   - Use só os cenários de `BACKGROUNDS` (`gerador/cenarios.py`) e os props com `@prop` (`gerador/props.py`).
     Textos dentro do celular: no máximo ~10 caracteres por linha.
4. **Revisar**: `python3 gerar.py --previa <arquivo>` e abra `videos/<arquivo>_previa.png`. Corrija texto cortado,
   personagem fora do quadro e cena vazia.
5. **Renderizar**: `python3 gerar.py --com-voz <arquivo1> <arquivo2>` (uns 10 min por vídeo).
   Se existir `narracoes/<arquivo>.mp3`, ela é usada no lugar da voz sintética.
6. **Entregar**
   - `python3 -I scripts/entregar_videos.py AAAA-MM-DD <arquivo1> <arquivo2>` sobe os .mp4, capas e legendas para o
     branch `entregas` (guarda só os últimos 7 dias) e imprime o link de download de cada vídeo.
   - Em `pauta/ideias.csv`, marque as ideias como `usada` e preencha `arquivo`.
   - Acrescente as linhas do dia em `agenda/AGENDA.md`: 12:00 para o 1º vídeo e 19:00 para o 2º, com o link de download.
   - `python3 -I scripts/analisar_desempenho.py` (põe os vídeos novos no metricas.csv) e
     `python3 -I scripts/mapa_do_codigo.py`.
   - Commit (roteiros, capas, .srt, roteiro .txt, legendas, pauta, desempenho, agenda, mapa. Os .mp4 não, eles vão no
     branch `entregas`) e `git push -u origin ccr-63874319-w6m1lr`. Se o push for recusado, rode `git fetch` + `git merge` e
     tente de novo.
7. **Resumo final** (é o que chega na notificação): os 2 títulos, os links de download, o horário sugerido de cada um
   e uma frase sobre o que o relatório mostrou.

## Para o dono do canal

- **Postar:** abra o link de download da agenda (ou o README do branch `entregas`), baixe o `.mp4` e poste no horário da agenda com o texto do `_legenda_post.txt`.
  A capa (`_capa.jpg`) serve de thumbnail.
- **Informar os números (o que faz o sistema evoluir):** 2 a 3 dias depois de postar, edite
  `desempenho/metricas.csv` no GitHub (dá pelo celular, no ícone de lápis) e preencha views, curtidas, comentários,
  compartilhamentos, salvamentos e retenção média (%). Aceita "12k", "1,5 mil" e "1.234".
  Também dá para mandar os números por mensagem numa sessão do Claude.
- **Voz melhor:** quando houver um conector ou plugin de voz, basta trocar a geração em `gerador/audio.py`
  (função `tts`) ou colocar o áudio em `narracoes/<arquivo>.mp3`.
