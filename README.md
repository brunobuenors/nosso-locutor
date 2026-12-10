# Nosso Locutor

Gerador de narração próprio (Chatterbox multilíngue) que roda de graça no GitHub Actions.

- As vozes de referência ficam **criptografadas** em `vozes/*.wav.enc`. O workflow abre com o segredo `LOCUTOR_KEY`, e o arquivo aberto nunca é salvo no repositório.
- Cada lote fica em `producao/<canal>/<caso>/falas.json`, e as falas prontas saem em `audio/...`.
- Para rodar: **Actions → Narrar falas → Run workflow**, informando o arquivo do lote.

## Cenas em vídeo (LTX-2.3 no Modal)

- Cada lote fica em `producao/ltx/<projeto>/cenas.json` (prompt em inglês, imagem opcional, 9:16, até 10 s, "volume" opcional: padrão 0.45, 0 = mudo).
- Para rodar: **Actions → Gerar cenas (LTX no Modal) → Run workflow**, informando o arquivo do lote. Os vídeos saem na pasta `saida` do lote, com um `relatorio.json` de tempo e custo.
- Usa os segredos `MODAL_TOKEN_ID` e `MODAL_TOKEN_SECRET` (e `HF_TOKEN`, opcional). O modelo fica guardado no Volume `ltx-modelos` do Modal e o script para sozinho antes de passar de US$ 25 no mês.

### Cenas com fala (LTX) e voz própria
- Na cena, `"fala"` é o texto em português que a pessoa diz olhando para a câmera (boca sincronizada pelo LTX).
- Com `"voz": "alicia"`, depois do LTX o workflow troca a voz gerada pela de `vozes/alicia.wav.enc` (Chatterbox VC), mantendo o ritmo da boca.
- Voz nova: **Actions → Adicionar voz**, com o nome e o link do áudio (10 a 30 s). O arquivo é criptografado com o `LOCUTOR_KEY`.

## Cenas de movimento (Wan 2.2 no Modal)
- Lote em `producao/wan/<projeto>/cenas.json`, mesmo formato do LTX, com `"imagem"` obrigatória. Vídeo mudo, 9:16, 5 s, 480p (padrão) ou `"qualidade": "720p"`.
- Para rodar: **Actions → Gerar cenas (Wan 2.2 no Modal) → Run workflow**. O gasto soma com o do LTX no mesmo limite do mês.

Criação e direção: Bruno de Assis Bueno · +55 51 99840-0796
