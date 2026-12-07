# DESIGN — Campanha 85s Hotelzinho Espaço Kid Mais

**Conceito:** "Mais tranquilidade para os pais. Mais alegria para as crianças."
**Sensação:** confiança, acolhimento, carinho, alegria e profissionalismo. É uma campanha de performance (Meta Ads → WhatsApp), não um vídeo institucional.

## Cores (extraídas do logo e já aprovadas nas peças anteriores)

| Papel | Hex | Uso |
|---|---|---|
| Céu claro | `#c9f1ff` | topo dos fundos claros, degradês sobre foto |
| Céu | `#7fd6f2` | base dos fundos claros |
| Turquesa | `#13a5c4` | fundos sólidos (cenas 2 e 8), molduras |
| Turquesa escuro | `#0b7f99` | contorno e sombra 3D dos títulos brancos |
| Azul profundo | `#0a4f61` | texto escuro, texto sobre amarelo, legendas |
| Amarelo | `#ffc61a` / sombra `#e8a300` | pílula da palavra-chave, fundo da cena 5 |
| Rosa | `#ff7eb6` / sombra `#e05596` | corações, adesivos |
| Roxo | `#9b6bff` / sombra `#7448d9` | adesivos, detalhes |
| Verde WhatsApp escuro | `#0f7a3d` | ícone e texto do WhatsApp (o verde padrão não passa no contraste) |

## Tipografia
- **Fredoka** 500/600/700 (arquivos em `assets/fonts/`, licença OFL). Arredondada, moderna e legível.
- **Títulos:** branco com contorno de 4px em turquesa escuro e sombra sólida de 10px embaixo (efeito 3D do logo).
- **Palavra-chave:** dentro de uma pílula amarela com texto azul profundo.
- **Legendas:** Fredoka 600, 46px, branco sobre caixa azul profunda a 88%, cantos de 28px, no máximo 2 linhas, faixa fixa entre y 1110 e 1240.

## Grade e área segura (Instagram Reels / Stories / Meta Ads)
- Texto só entre **y 270 e 1248** e **x 65 a 1015** (zona livre do Reels; o `check --safe-zone reels` valida).
- Fotos e grafismos podem passar dessas margens; texto não.
- Os títulos ficam no terço superior (y 300 a 700), as legendas na faixa de baixo e a composição de fotos no meio.

## Linguagem visual
- **Molduras orgânicas:** bolha, arco, círculo, polaroide e recorte ondulado. Cada cena usa uma forma diferente.
- **Grafismos desenhados à mão:** corações e estrelas com traço que se desenha (stroke-dashoffset), linhas tracejadas, rabiscos e confete.
- **Profundidade:** fotos em camadas com sombras suaves, parallax entre foto e moldura e efeito Ken Burns (zoom e deslocamento lentos) em toda foto.
- **Transições:** formas de cor da marca cobrem e revelam a tela (círculo, faixa diagonal, bolhas e onda); entre a experiência e a emoção, uma passagem suave em branco.
- **Movimento:** entradas com `back.out` (elástico leve), saídas com `power2.in` e nada em `linear`, exceto as derivas contínuas. Cada palavra tem uma entrada diferente (slam, subir, girar, máscara, digitar).
- **Evitar:** cara de slide, excesso de elementos infantis, o mesmo layout em duas cenas seguidas, botão desenhado que pareça clicável.

## Fotos
- Ficam em `assets/fotos/`, com nome `foto-NN-descricao.jpg`. Para trocar, basta substituir o arquivo com o mesmo nome.
- **Atenção:** as fotos atuais são **provisórias**, frames dos vídeos que o cliente já enviou e uma foto mandada no chat. O briefing pede as fotos do Instagram (crianças já autorizadas). Este ambiente não consegue acessar o Instagram, então elas precisam vir por upload.
- Nunca gerar crianças fictícias nem alterar rostos.

## Som
- **Trilha original** gerada em código (`tools/build_audio.py`), 96 BPM, progressão I–V–vi–IV em Dó, com seções: dinâmica → leve → alegre → alegre cheia → delicada → acolhedora → comercial.
- **Ducking** de −9 dB sob a voz, já aplicado na trilha.
- **Efeitos** sintetizados (whoosh, pop, brilho, tick, confete, destaque) e posicionados pela lista `sfx` do TIMELINE.json.
- A narração é sempre o elemento principal.
