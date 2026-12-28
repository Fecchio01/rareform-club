# Prompts de vídeo POV e apresentação de produto no Google Flow

Este arquivo cobre somente vídeos POV, unboxing e apresentação direta de produtos para TikTok Shop. Os prompts de modelo/fashion ficam em outro fluxo e não devem ser misturados aqui.

## Direção do projeto

- Entregar primeiro o prompt da imagem de abertura; depois o prompt de vídeo para Veo 3.1 Lite.
- Padrão atual de vídeo para Veo 3: 8 segundos, vertical 9:16.
- POV realista: câmera na altura natural dos olhos de quem está apresentando ou câmera superior de bancada, conforme o produto. A cena deve parecer filmada por uma pessoa, com pequenas variações naturais de mão e perspectiva, sem aparência de comercial 3D.
- Cenário por formato: mesa de madeira ou mesa branca para acessórios, caixas e unboxing; tapete neutro para bermudas e peças que serão exibidas deitadas. Para camisa em cabide, usar ambiente claro.
- O produto precisa corresponder à foto de referência. Preservar cor, material, tamanho relativo, formato, costuras, embalagem, componentes, logotipos e marcas visíveis. Não inventar especificações nem detalhes.
- Se houver mãos do apresentador, manter o mesmo par de mãos e antebraços tatuados durante todo o vídeo, ambos com luvas pretas e acessórios discretos. Não criar mão nua, terceira mão, braço novo, dedos extras, mãos duplicadas ou luva que muda de mão. Uma mão fica responsável por estabilizar; a outra faz uma ação por vez. Só trocar essas funções quando a ação terminar claramente.
- Evitar que mãos, caixa, produto ou sombra cubram o principal detalhe por tempo demais. Manter anatomia, escala, contato e sombras coerentes com a luz.
- Variar os ângulos com uma trajetória contínua e suave: visão geral, leve ângulo diagonal e close de detalhe. A câmera aproxima uma vez de forma lenta e permanece no close tempo suficiente para mostrar o detalhe. Evitar zoom de vai e volta, oscilação lateral, cortes bruscos e movimentos rápidos.
- Para vídeo POV de unboxing, a sequência deve ser fisicamente possível: caixa fechada; uma mão estabiliza; a outra abre; pausa curta; produto é retirado ou revelado; detalhe é mostrado. Não pular etapas nem fazer o produto aparecer antes de a embalagem ser aberta.
- Cada trecho do prompt deve descrever uma ação visual simples e observável. Não empilhar ações simultâneas ou movimentos contraditórios.
- O som de fundo será adicionado no TikTok depois da geração. Não inserir instruções de música, trilha, fala ou áudio no prompt do Flow; isso evita acionar a geração de áudio do Veo quando o objetivo é somente imagem.
- O Flow pode falhar mesmo com prompt válido. Se falhar, manter a imagem de referência e reduzir primeiro a quantidade de ações simultâneas, preservando a sequência principal. Não remover a descrição física do produto nem os controles de continuidade.

## Fluxo de criação

1. Confirmar o produto pela página, fotos ou vídeo de referência. Se o link não puder ser lido, pedir captura de tela ou imagem do produto antes de escrever detalhes específicos.
2. Criar a imagem inicial no Flow com o produto já coerente com o cenário escolhido. A imagem precisa mostrar o quadro inicial do vídeo, sem ações em andamento.
3. Usar a imagem gerada como quadro inicial e a foto original como referência de identidade do produto.
4. Criar um prompt de vídeo curto, dividido por tempo, com no máximo uma ação principal por trecho.
5. Adicionar música no TikTok após exportar o vídeo, se essa versão pedir música.

## Modelo de prompt para imagem POV/unboxing

Substituir os campos entre colchetes pelos detalhes confirmados do produto e da embalagem. Não enviar os campos sem preencher ao Flow.

```text
Create a photorealistic vertical 9:16 first-person POV product-video opening frame. Reproduce the exact [PRODUCT] and its real packaging from the supplied reference images. Preserve the confirmed [COLOR, MATERIAL, SHAPE, SIZE, VISIBLE MARKINGS, AND DISTINCTIVE DETAILS]; do not redesign, replace, add, or remove any product feature.

Place the [CLOSED BOX / PRODUCT] on a clean [WOODEN / WHITE] table in a bright, naturally lit room. Compose it as a believable phone-camera view from the presenter’s perspective, with realistic scale, lens perspective, contact shadows, and slight natural handheld imperfection. The product or package is already clearly visible and centered before any action begins.

Show only the same two tattooed male forearms and hands, both wearing fitted black gloves and subtle wrist accessories. The left gloved hand rests naturally beside the [BOX / PRODUCT] without covering its identifying details; the right gloved hand is poised nearby, ready for the first action. Exactly two hands and two forearms; no bare skin on the hands, extra hands, duplicated arms, extra fingers, or reflection that looks like another hand.

Keep the package closed in this opening frame if the video is an unboxing. Keep all packaging text and logos faithful to the reference and legible only where present in the reference. No added labels, captions, props, graphics, or invented brand marks. Natural documentary product photography, realistic texture, soft daylight, clean composition.
```

## Modelo de prompt de vídeo POV/unboxing — Veo 3.1 Lite

Preencher todos os campos com detalhes confirmados. Ajustar as ações à embalagem real; não pedir uma tampa, lacre, gaveta ou componente que o produto não tenha.

```text
Create a 7-second vertical 9:16 photorealistic first-person POV product video. Use the supplied staged image as the exact opening frame and scene reference. Use the original product photos as the source of truth for the product and packaging.

Keep the exact [PRODUCT] unchanged: [CONFIRMED COLOR, MATERIAL, SHAPE, SIZE, PARTS, MARKINGS, AND DISTINCTIVE DETAILS]. Keep the real [PACKAGING TYPE] and its actual opening method. Do not invent, replace, remove, resize, or redesign anything.

Maintain one consistent presenter: exactly two tattooed male forearms and two hands, both in fitted black gloves with the same subtle wrist accessories throughout. The left hand stabilizes the package or product. The right hand performs the action. Keep both hands anatomically natural and visible only when needed. No bare hand, extra hand, third arm, duplicate hand, extra fingers, changing gloves, or independent hand appearing from nowhere.

0.0–1.5 seconds: Hold a steady POV view of the closed package on the [WOODEN / WHITE] table. Both hands settle naturally into position; the left hand steadies the package and the right hand approaches the real opening.
1.5–3.5 seconds: The right hand opens the package once using its real [CONFIRMED OPENING METHOD]. The left hand keeps it steady. Move slowly and keep the package’s shape and perspective consistent.
3.5–5.0 seconds: Reveal the exact product inside. Pause briefly so the viewer can see it. Do not make the product appear before the package is opened.
5.0–6.3 seconds: Make one slow, continuous camera move closer to the most important confirmed detail, [DETAIL]. The right hand may point to or gently touch that detail once while the left hand continues stabilizing the product. Do not cover the detail.
6.3–7.0 seconds: Hold a clear close view, then settle without pulling rapidly away. Keep the product recognizable and in focus.

Use natural hand speed, believable contact, soft daylight, realistic shadows, and a stable phone-camera perspective. Camera movement is one smooth approach with a slight diagonal angle change; no fast zoom, no zooming in and back out, no side-to-side swaying, no abrupt cut, and no unnecessary rotation. Preserve the product’s exact proportions and packaging throughout. No new objects or visual elements.
```

## Modelo de apresentação POV sem abrir embalagem

Usar quando o vídeo campeão mostra o produto diretamente, ou quando a embalagem não é importante. Não acrescentar ações de unboxing.

```text
Create a 7-second vertical 9:16 photorealistic first-person POV product video. Use the supplied staged image as the opening frame and the original product photo as the exact product reference.

Show the exact [PRODUCT] on a [WOODEN / WHITE] table. Preserve its real [COLOR, MATERIAL, SHAPE, SIZE, COMPONENTS, MARKINGS, AND DETAILS]. Do not alter proportions, add parts, or invent product claims.

Keep one consistent pair of tattooed male forearms and hands, both wearing fitted black gloves and the same subtle wrist accessories. The left hand stays in a stable supporting role; the right hand performs one simple demonstration at a time. Exactly two hands and two forearms. No bare hand, extra hand, third arm, duplicate hand, extra fingers, or changing gloves.

0.0–1.5 seconds: Stable POV full view of the product on the table.
1.5–3.2 seconds: The right hand gently turns or repositions the product once, only if the real product can move that way. The left hand steadies it.
3.2–5.5 seconds: Slowly move the camera closer to [CONFIRMED FEATURE]. The right hand indicates or touches the feature once without hiding it.
5.5–7.0 seconds: Hold a natural close view, then make a small smooth angle change to show [SECOND CONFIRMED FEATURE]. Keep the approach slow and do not pull the camera rapidly away.

Keep movement physically plausible, calm, and continuous. Use soft natural light, realistic texture, contact shadows, stable focus, and believable phone-camera perspective. Maintain the product’s identity in every frame. No unnecessary rotation, fast zooming, zooming in and out, side-to-side swaying, abrupt cuts, or new objects.
```

## Camisas caneladas — decisões dos testes anteriores

- As versões preta e branca foram preparadas em cabide simples, em cenário claro.
- A camisa fica vazia e cai pela gravidade. Não usar corpo, manequim ou volume de alguém vestindo.
- Não puxar a barra para baixo. A mão pode apoiar uma pequena parte da barra por baixo, sem alongar a peça.
- Mostrar a frente inteira, aproximar lentamente de gola/costura/textura e voltar à composição inteira com movimento contínuo.
- Criar variação de ângulo pelo deslocamento da câmera, sem virar a camisa de lado nem fazê-la adquirir uma silhueta humana.

## Bermudas — decisões dos testes anteriores

- A bermuda fica deitada com a frente visível sobre tapete neutro, preservando corte, cor, comprimento, cintura, cordões e bolsos da referência.
- O tecido repousa no tapete; não deve parecer vestido por uma pessoa invisível nem ficar esticado ou alongado.
- Um par consistente de mãos tatuadas com luvas pretas pode segurar a cintura ou tocar a peça uma vez. A ação deve ser lenta, com contato visível e sem esticar a roupa.
- A câmera pode variar da vista superior para uma diagonal suave e aproximar uma vez do bolso e do tecido. Manter o close estável antes do fim.
- Não fazer movimento repetido de um lado para outro, zoom rápido de aproximação/afastamento ou troca repentina de mãos.

## Produto campeão — óculos masculino preto

### O que foi observado no vídeo de referência

- O vídeo público tem 10 segundos. A legenda visível diz: “todo homem estiloso deveria ter um desse”.
- Produto observado: óculos escuros pretos, armação espessa e angular, formato retangular amplo tipo wayfarer, lentes escuras e hastes pretas.
- Há um detalhe dourado retangular na haste, perto da dobradiça.
- O cenário de referência mostra um estojo preto rígido e um pano preto com marca em dourado. Preservar os nomes e logotipos somente se a imagem original do produto permitir leitura correta; não inventar texto.
- Público provável, como inferência da legenda e do visual: homens que gostam de moda masculina, streetwear e acessórios pretos de destaque. A imagem deve passar estilo urbano e uso diário, sem cenário luxuoso artificial nem estética feminina.
- O vídeo fornece referência visual do design, mas o frame observado não confirma material, medidas, proteção UV, polarização ou outros atributos. Não afirmar essas características sem a página ou ficha do produto.
- Vale usar o frame do vídeo como referência visual para a silhueta e o detalhe dourado. Se estiver disponível, anexar também a foto oficial do anúncio em alta resolução para acertar dobradiça, lentes, embalagem e marca.

### Prompt da imagem inicial

A imagem deve mostrar o conjunto já disposto de modo natural sobre mesa de madeira clara. Os óculos ficam abertos e visíveis, com estojo e pano ao lado. Esse quadro permite que o vídeo comece com uma visão geral e depois mostre o óculos sendo levantado. A imagem de referência do TikTok deve ser anexada ao Flow junto do prompt.

```text
Create a photorealistic vertical 9:16 first-person POV product-video opening frame. Use the attached TikTok reference frame and official product photos as visual references for the exact sunglasses, case, cloth, and visible branding.

Show the same black men’s sunglasses from the reference: a broad angular rectangular, wayfarer-style silhouette, thick black frame, dark lenses, black temples, and the small rectangular gold accent near the hinge. Preserve the exact frame outline, lens shape, thickness, hinge position, gold accent, temple shape, proportions, and finish shown in the references. Do not add a logo to the frame or invent product specifications.

Arrange the sunglasses folded naturally on a clean light-oak tabletop, with the front frame clearly visible and angled slightly toward the camera. This gives the video a believable first action: unfolding the temples once before lifting the glasses. Place the real black hard case behind them and the black branded cleaning cloth beside the case, matching the reference. Keep the glasses as the clear focal point; do not let the case, cloth, hands, or shadows cover the gold hinge detail or lenses. Use a simple bright room with soft daylight and realistic contact shadows. Make it feel like a real phone-camera product shot, not a luxury campaign or a 3D render.

Show the same pair of tattooed male forearms and matching black-gloved hands. The left thumb and index finger are already gently holding the end of the left folded temple; the right thumb and index finger are already gently holding the end of the right folded temple. The front frame stays flat on the table. This is the exact starting hand position for the video’s opening action. Keep exactly two hands and two forearms, with subtle wrist accessories. No bare hand, extra hand, duplicated arm, extra fingers, or reflections that resemble extra hands.

Keep packaging and branding faithful to the supplied reference. Do not create readable brand text unless it is clearly visible in the reference. No captions, on-screen text, graphics, extra props, or invented product claims. Natural perspective, realistic scale and materials, crisp focus on the sunglasses, vertical 9:16 composition.
```

### Prompt do vídeo — óculos masculino preto, apresentação POV natural

A nova direção mantém contato físico com o produto durante toda a tomada. Sem cortes, sem soltar os óculos antes do close e sem movimento do produto por conta própria. As hastes abrem enquanto a armação está apoiada; depois as mãos levantam e apresentam os óculos.

```text
Create an 8-second vertical 9:16 photorealistic first-person POV product video. Use the supplied image as the exact opening frame and preserve the sunglasses from the product reference.

The same black sunglasses remain in the presenter’s hands or in direct contact with the table throughout the entire shot. Keep their broad rectangular frame, dark lenses, black temples, and small gold hinge details unchanged. Keep the same light wooden table, black case, cleaning cloth, daylight, tattooed forearms, and black gloves.

0.0–0.8 seconds: Hold a steady overhead view. The sunglasses lie folded and flat on the table. Each gloved hand is already holding the tip of one folded temple.
0.8–2.8 seconds: Open the sunglasses naturally while the front frame stays flat on the table. Each hand gently rotates the temple it is holding outward around its visible hinge, parallel to the tabletop. Keep each glove in contact with its temple until both arms are fully open. The frame does not lift.
2.8–3.6 seconds: The hands move from the temple tips to a natural holding position at the outer frame and hinges. Keep the glasses supported at all times.
3.6–4.8 seconds: Lift the open glasses smoothly from the table and hold the complete front frame steady toward the viewer. Both hands remain visibly connected to the frame.
4.8–5.6 seconds: Turn the glasses once to a gentle three-quarter angle to show the side profile and gold hinge detail. Keep the movement slow and controlled.
5.6–6.8 seconds: Bring the glasses toward the camera in one slow, natural movement while both hands continue holding them. Keep the full frame visible and in focus; do not let the glasses change shape.
6.8–8.0 seconds: Hold the close presentation still. Make only a small wrist adjustment to catch the lens and gold hinge in the light. The glasses remain supported by the same hands.

Use one continuous POV shot with a steady camera and soft daylight. Show the real hand action clearly: the temples rotate only when the gloved fingers turn them at the hinges, and the glasses move only when the hands move them. Keep the pair recognizable and mostly fully framed during the close presentation. No cuts, no hands leaving the product, no independent product movement, no self-opening temples, no bent or duplicated arms, no warped lenses, no extra hands or fingers, and no sudden camera zoom.
```

### Direção para o vídeo futuro

- A imagem acima serve como primeiro quadro e referência de identidade; as mãos já começam segurando as pontas das hastes dobradas. A foto oficial serve para confirmar os detalhes do produto.
- A duração atual dos vídeos para Veo 3 é 8 segundos. O close deve ser um plano macro separado por corte limpo, com o produto parado na mesa e sem mãos no quadro. Não trazer os óculos até a lente nem usar zoom digital.
- Variar a apresentação com uma vista geral sobre a mesa, um ângulo frontal/diagonal do produto na mão e um close estável da armação e da dobradiça dourada. Manter a câmera quase fixa no close.
- A mão que não segura o óculos estabiliza o estojo ou permanece fora do enquadramento; não deve aparecer uma terceira mão. A mesma mão segura a armação com cuidado pelas hastes, sem cobrir as lentes nem a dobradiça.
- Usar movimentos diferentes uma vez cada: levantar o produto, girar suavemente para revelar o lado, trazer o óculos perto da lente para o close e segurar firme. Não repetir aproximação e afastamento.


### Versão de repetição após “Audio generation failed”

A tela de erro diz que o áudio falhou, embora o prompt não peça trilha nem fala. A documentação do Flow diz que essa falha pode acontecer quando o Veo não gera áudio aceitável e recomenda tentar novamente ou testar outro prompt. Uma versão visual mais enxuta pode reduzir variáveis, mas não garante corrigir uma falha interna do áudio.

```text
Create a 7-second vertical 9:16 photorealistic POV product video using the supplied image as the exact first frame and the product reference as the source of truth.

Show the same black sunglasses: broad angular rectangular frame, thick black rims, dark lenses, black temples, and a small rectangular gold detail beside the hinge. Keep the shape, proportions, color, and finish unchanged. Keep the black case and cleaning cloth on the light-oak table.

Maintain the same two tattooed forearms and two black-gloved hands throughout. The left hand steadies the frame. The right hand unfolds the temples once, then lifts the glasses. No other hands or arms appear.

Begin with a steady view of the folded glasses on the table. The hands open the temples once and lift the glasses smoothly. Hold the glasses front-facing for a moment, then turn them slightly to show the side and gold hinge. Bring the glasses physically closer to the lens for a clear close-up; do not zoom the camera. Keep the close-up steady until the video ends.

Use natural hand movement, soft daylight, and realistic shadows. Preserve the same product in every frame. No sudden cuts, repeated movement, added objects, captions, or invented branding.
```

Se essa versão também retornar “Audio generation failed”, não interpretar como confirmação de que o prompt visual está errado: o Flow identifica essa mensagem como falha da etapa de áudio e informa que a tentativa será reembolsada. Usar a opção de vídeo silencioso nas configurações do projeto somente se ela estiver disponível nessa interface móvel; não instruir o usuário a procurar uma opção que não aparece no app.
