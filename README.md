# Nosso Locutor

Gerador de narração próprio (Chatterbox multilíngue) que roda de graça no GitHub Actions.

- As vozes de referência ficam **criptografadas** em `vozes/*.wav.enc`. O workflow abre com o segredo `LOCUTOR_KEY`, e o arquivo aberto nunca é salvo no repositório.
- Cada lote fica em `producao/<canal>/<caso>/falas.json`, e as falas prontas saem em `audio/...`.
- Para rodar: **Actions → Narrar falas → Run workflow**, informando o arquivo do lote.

Criação e direção: Bruno de Assis Bueno · +55 51 99840-0796
