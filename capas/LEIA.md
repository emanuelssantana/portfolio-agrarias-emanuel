# Capas animadas

Sete capas de 960 x 540, sem som, em laço. Saem em `site/img/capa-*.mp4` e `capa-*.webp`.

- `render.cjs <cena>`: guapore, fogo, trilha, ficha e artigo. Com `--teste`, gera só uma folha de quadros.
- `video.cjs <cena>`: viveiro e praca, a partir dos vídeos originais de Emanuel.
- `emenda.py`: mede se o laço salta.
- `capturar_tabuleiro.cjs`: tira a imagem limpa do tabuleiro público. Só lê; bloqueia qualquer envio.

Antes de rodar: `CAPAS_TMP` (pasta de rascunho) e `PLAYWRIGHT` (caminho do playwright-core).
A capa do fogo usa os 60 dias mais novos da pasta de dados do mapa. Rode de novo para atualizar.
- `contraste.py`: mede o contraste do texto. No Guaporé, a linha "titulo" cai dentro dos números grandes e não vale; use a linha "apoio".
