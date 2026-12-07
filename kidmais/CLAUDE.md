# Kid+ Hotel Infantil — guia do projeto

Esta pasta é só do **Kid+ Hotel Infantil** (Hotelzinho Espaço Kid Mais). Nós somos a agência de marketing deles.
Leia este guia inteiro antes de criar qualquer peça. Responda sempre em **português do Brasil**.

## O cliente

- **Nome:** Kid+ Hotel Infantil (no Instagram: Hotelzinho Espaço Kid Mais). Na fala, "Kid Mais".
- **Instagram:** @hotelzinhoespacokidmais
- **Cidade:** Sertãozinho – SP.
- **O que é:** hotelzinho infantil, um espaço onde os pais deixam os filhos para brincar e ser cuidados enquanto trabalham ou resolvem compromissos.
- **Público:** os **pais**, principalmente mães que trabalham. A criança é o "hóspede", mas quem decide é o adulto, e o que ele compra é **confiança**.
- **Slogan que usamos:** "Seu filho feliz. Você tranquila."
- **Conceito da marca:** "hotel" para crianças. O logo tem uma mala com um ursinho, sol, nuvens, avião de papel e gizes de cera, e o "+" significa "mais cuidado, mais diversão".

### O que AINDA NÃO sabemos (perguntar antes de afirmar)
Endereço, número do WhatsApp, horários, faixa etária, preços, se fazem pernoite ou festas, e os diferenciais reais (câmeras, equipe, alimentação).
Não conseguimos ler o Instagram deles (exige login). **Nunca invente esses dados.** Os textos genéricos que usamos até agora ("Equipe atenciosa", "Ambiente seguro e limpinho", "atenção o tempo todo") ainda precisam ser confirmados pelo cliente.

## Identidade visual

**Fonte:** Fredoka (Google Fonts), pesos 500, 600 e 700. É arredondada e infantil.

| Cor | Hex | Uso |
|---|---|---|
| Céu claro | `#c9f1ff` | topo do degradê de fundo |
| Céu | `#7fd6f2` | base do degradê de fundo |
| Turquesa | `#13a5c4` | cards, fundos sólidos |
| Turquesa escuro | `#0b7f99` | contorno e sombra dos títulos brancos |
| Azul profundo | `#0a5a6e` / `#0a4f61` | texto escuro, texto sobre amarelo |
| Amarelo | `#ffc61a` | pílulas de destaque, raios de sol |
| Amarelo escuro | `#e8a300` | sombra das pílulas |
| Rosa | `#ff7eb6` | corações, carimbos, detalhes |
| Roxo | `#9b6bff` | detalhes (blocos, giz) |
| Verde WhatsApp (escurecido) | `#0f7a3d` | botão "Agende pelo WhatsApp" (o verde padrão não passa no contraste) |

**Estilo dos títulos:** texto branco com contorno turquesa escuro e sombra sólida embaixo (efeito 3D, como no logo). A palavra-chave vai numa **pílula amarela** com texto azul profundo.

**Elementos já usados no vídeo:** céu com nuvens, sol girando, cards turquesa com ícones (blocos, maçã, lua, estrela), escudo com check e coração.
**Importante:** o cliente pediu que os posts **não repitam o visual do vídeo**. Cada peça nova deve ter layout próprio, mantendo só cores, fonte e logo.

**Logo:** `posts/logo.png` (1254x1254, com fundo azul-claro arredondado).

## O que já foi feito

1. **Vídeo de apresentação** (`video/`): Reels de 1080x1920 e 32s, feito no HyperFrames. Final em `video/kidmais-apresentacao.mp4`.
   - 6 cenas: pergunta-gancho, recebido com carinho, atividades, segurança, "Seu filho feliz. Você tranquila.", logo + WhatsApp.
   - **Locução:** ElevenLabs, voz **Vitoria** (`vjVNnbXz7eaZxrKoH3V8`), modelo `eleven_v4`, com tags de emoção ([warm], [cheerful]...). O cliente aprovou essa voz.
   - Trilha original gerada em código (sem direitos autorais).
2. **3 posts estáticos** (`posts/`), 1080x1350 (feed 4:5):
   - Post 1, Apresentação (`posts.html`, seção `#p1`): logo grande, "Olá, somos o Kid+". **O cliente gostou deste.**
   - Post 2, "4 motivos pro seu filho amar ficar aqui" (`posts-v2.html`): fundo turquesa, layout editorial, números 01–04 só com contorno amarelo, avião de papel e gizes.
   - Post 3, "Ticket de reserva" (`posts-v2.html`): fundo amarelo com raios, ingresso "Kid+ Hotel / Reserva infantil" com Hóspede, Bagagem, Incluso, carimbo rosa "CHECK IN" e botão "Reserve pelo WhatsApp".
3. Vídeo "Atividades – textura" (`kidmais/video-atividades/`): Reels 1080x1920, 32s, com vídeos reais das crianças na brincadeira sensorial em molduras brancas, títulos cinéticos e adesivos de palavras ("aperta", "espalha", "descobre!"). Locução Vitoria eleven_v4. Final: `kidmais/video-atividades/kidmais-atividades.mp4`.
4. Vídeo "Túnel de aventura" (`kidmais/video-tunel/`): Reels 1080x1920, 26,5s. Roteiro de transformação ("No que uma mesa se transforma?" → túnel de aventura → passos 1-2-3 Entra/Atravessa/Sai sorrindo → tela dividida com "corpo, coragem, imaginação" → vídeo em círculo "Aqui, até a mesa vira diversão!" → "Vem brincar com a gente!" + WhatsApp). Vídeo em tela cheia com degradê de céu no topo. Final: `kidmais/video-tunel/kidmais-tunel.mp4`.
5. Campanha de 85s para tráfego pago (`kidmais/campanha-85s/`): Reels/Stories/Meta Ads 1080x1920, 30fps, 9 cenas (gancho com "Em Sertãozinho?", rotina, marca, acolhimento, experiência, memórias, benefício, convite "AGENDE SUA VISITA!" com seta para o botão "Enviar mensagem" do anúncio, assinatura). Sub-composições HyperFrames em `compositions/`, legendas palavra a palavra (Scribe), trilha e efeitos gerados por `tools/build_audio.py`, SRT em `legendas.srt`. Legenda numa faixa livre logo acima da interface do Reels (y 1275–1360, nada passa por baixo dela) e logo fixo grande (240px, y 1620–1860) no canto inferior esquerdo do início ao fim (`compositions/logo-fixo.html`). **As fotos em `assets/fotos/` são provisórias** (frames dos vídeos já enviados); trocar pelas fotos autorizadas do Instagram e renderizar de novo. Final: `kidmais/campanha-85s/renders/kidmais-campanha-85s.mp4`.

## Como produzimos

- **Posts:** HTML + CSS renderizado em PNG com Playwright (`deviceScaleFactor: 1`, viewport 1080x1350, screenshot de cada `<section>`). Para editar: mude o HTML e gere as imagens de novo.
- **Vídeos:** HyperFrames (`npx hyperframes`, versão fixada 0.9.85), composição HTML + GSAP.
  - Sempre rode `npm run check` e `npx hyperframes snapshot --at ...`, e **olhe os frames** antes de renderizar.
  - Render: `npx hyperframes render -o saida.mp4`.
- **Locução:** gere na ElevenLabs. Se o download direto falhar, peça para a pessoa baixar o MP3 no flow da ElevenLabs e enviar no chat. Depois corte o áudio pelas pausas (silêncio abaixo de cerca de -38 dB) e encaixe cada frase na cena correspondente.
- **Revisão:** sempre gere uma folha com as peças lado a lado e confira sobreposições, centralização e textos cortados antes de entregar.

## Preferências do cliente (aprendidas)

- Quer as peças **centralizadas** e alinhadas; reclama de elementos desalinhados.
- Não quer elementos encostando no texto (nuvens, ícones).
- Gosta de ver a peça pronta, não só a ideia. Mostre o resultado e explique em poucas linhas.
- Textos curtos, calorosos, voltados para a mãe ou o pai. Emojis com moderação nas legendas, nunca nas artes.
- Nada em inglês nas artes (ex.: use "ENTRADA VIP", não "ADMIT ONE").

## Pendências

- Fotos autorizadas do Instagram para a campanha de 85s (substituir `campanha-85s/assets/fotos/foto-NN-*.jpg`, mesmos nomes).
- Número do WhatsApp na tela final do vídeo e no post 3.
- Confirmar os diferenciais reais para trocar os textos genéricos.
- Fotos e vídeos reais do espaço e da equipe (com autorização de imagem dos pais) para as próximas peças.
