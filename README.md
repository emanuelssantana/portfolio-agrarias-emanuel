---
title: Portfólio de Emanuel Santana
emoji: 🛰️
colorFrom: green
colorTo: yellow
sdk: static
app_file: index.html
pinned: false
---

# Portfólio de Emanuel Santana

Site de portfólio e currículo em sensoriamento remoto, geoprocessamento e floresta, em Rondônia. A capa desenha o rio Guaporé com as 1.234 praias inventariadas na [pesquisa](https://ri.unir.br/handle/123456789/7525), ano a ano.

- **Demonstração:** https://huggingface.co/spaces/emanuelssantana/portfolio-agrarias-emanuel
- **Endereço oficial, em WordPress:** https://agenciacriativoprime.com.br/portfolios/engenheiroflorestalemanueljosenerisantana/ (no ar desde 23/12/2026)

## Como funciona
| Arquivo | Uso |
|---|---|
| `curriculo.json` | Todo o conteúdo. Edite aqui |
| `gerar.py` | Gera `site/index.html` |
| `gerar_curriculo.py <pasta>` | Gera o currículo em PDF e Word |
| `empacotar.py` | Monta o plugin do WordPress |
| `site/` | Site estático pronto, sem banco e sem cookies |
| `wordpress/` | Plugin que cria a página do portfólio, com o cabeçalho e o rodapé do site da agência |

Requisitos: Python 3 com `pillow`, `pymupdf` e `python-docx`, e Google Chrome para o PDF.

## WordPress
Envie `wordpress/portfolio-agrarias-emanuel.zip` em Plugins > Adicionar > Enviar plugin. Desativar o plugin volta a página para rascunho. Depois de atualizar, limpe o cache só da página 460 em LiteSpeed Cache > Caixa de ferramentas > Limpar por > ID do post.

## Dados e licenças
Os dados das praias vêm do painel público da pesquisa e não trazem localização de ninhos. As licenças de terceiros estão em `LICENCAS.md`. Textos e fotos são de Emanuel Santana.

O código foi desenvolvido com assistentes de IA.

## Estilo
Edite `estilo.src.css`. O `gerar.py` cria `site/estilo.css` com tudo restrito a `.pae`, para não afetar o cabeçalho da agência.

## Fotos
`preparar_fotos.py` recorta, reduz e remove todos os metadados, inclusive GPS, sem mudar a cor. Não use `preparar_retratos.py`, `preparar_paisagens.py` nem `preparar_carrossel.py`: são antigos e deixam a pele opaca.
