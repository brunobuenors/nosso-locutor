# Nosso Locutor

Gerador de narração próprio (Chatterbox multilíngue) que roda de graça no GitHub Actions.

- As vozes de referência ficam **criptografadas** em `vozes/*.wav.enc`. O workflow abre com o segredo `LOCUTOR_KEY`, e o arquivo aberto nunca é salvo no repositório.
- Cada lote fica em `producao/<canal>/<caso>/falas.json`, e as falas prontas saem em `audio/...`.
- Para rodar: **Actions → Narrar falas → Run workflow**, informando o arquivo do lote.

## Cenas em vídeo (LTX-2.3 no Modal)

- Cada lote fica em `producao/ltx/<projeto>/cenas.json` (prompt em inglês, imagem opcional, 9:16, até 10 s, "volume" opcional: padrão 0.45, 0 = mudo).
- Para rodar: **Actions → Gerar cenas (LTX no Modal) → Run workflow**, informando o arquivo do lote. Os vídeos saem na pasta `saida` do lote, com um `relatorio.json` de tempo e custo.
- Usa os segredos `MODAL_TOKEN_ID` e `MODAL_TOKEN_SECRET` (e `HF_TOKEN`, opcional). O modelo fica guardado no Volume `ltx-modelos` do Modal e o script para sozinho antes de passar de US$ 25 no mês.

Criação e direção: Bruno de Assis Bueno · +55 51 99840-0796
