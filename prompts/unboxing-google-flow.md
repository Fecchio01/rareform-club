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
- Para image-to-video, tratar a imagem de entrada como o primeiro quadro: nela ficam produto, cena, mãos, pose inicial e estilo. O prompt de vídeo deve focar no movimento e complementar a imagem, sem repetir uma descrição extensa do que já está visível.
- Manter uma ação principal por geração quando a identidade do objeto depende de peças articuladas ou de uma pegada precisa. Validar a abertura primeiro; testar levantamento, rotação e close em outra geração se eles causarem deriva visual.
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
Create an 8-second vertical 9:16 photorealistic first-person POV product video. Use the supplied staged image as the exact opening frame and scene reference. Use the original product photos as the source of truth for the product and packaging.

Keep the exact [PRODUCT] unchanged: [CONFIRMED COLOR, MATERIAL, SHAPE, SIZE, PARTS, MARKINGS, AND DISTINCTIVE DETAILS]. Keep the real [PACKAGING TYPE] and its actual opening method. Do not invent, replace, remove, resize, or redesign anything.

Maintain one consistent presenter: exactly two tattooed male forearms and two hands, both in fitted black gloves with the same subtle wrist accessories throughout. The left hand stabilizes the package or product. The right hand performs the action. Keep both hands anatomically natural and visible only when needed. No bare hand, extra hand, third arm, duplicate hand, extra fingers, changing gloves, or independent hand appearing from nowhere.

0.0–1.5 seconds: Hold a steady POV view of the closed package on the [WOODEN / WHITE] table. Both hands settle naturally into position; the left hand steadies the package and the right hand approaches the real opening.
1.5–3.5 seconds: The right hand opens the package once using its real [CONFIRMED OPENING METHOD]. The left hand keeps it steady. Move slowly and keep the package’s shape and perspective consistent.
3.5–5.0 seconds: Reveal the exact product inside. Pause briefly so the viewer can see it. Do not make the product appear before the package is opened.
5.0–6.8 seconds: Make one slow, continuous camera move closer to the most important confirmed detail, [DETAIL]. The right hand may point to or gently touch that detail once while the left hand continues stabilizing the product. Do not cover the detail.
6.8–8.0 seconds: Hold a clear close view, then settle without pulling rapidly away. Keep the product recognizable and in focus.

Use natural hand speed, believable contact, soft daylight, realistic shadows, and a stable phone-camera perspective. Camera movement is one smooth approach with a slight diagonal angle change; no fast zoom, no zooming in and back out, no side-to-side swaying, no abrupt cut, and no unnecessary rotation. Preserve the product’s exact proportions and packaging throughout. No new objects or visual elements.
```

## Modelo de apresentação POV sem abrir embalagem

Usar quando o vídeo campeão mostra o produto diretamente, ou quando a embalagem não é importante. Não acrescentar ações de unboxing.

```text
Create an 8-second vertical 9:16 photorealistic first-person POV product video. Use the supplied staged image as the opening frame and the original product photo as the exact product reference.

Show the exact [PRODUCT] on a [WOODEN / WHITE] table. Preserve its real [COLOR, MATERIAL, SHAPE, SIZE, COMPONENTS, MARKINGS, AND DETAILS]. Do not alter proportions, add parts, or invent product claims.

Keep one consistent pair of tattooed male forearms and hands, both wearing fitted black gloves and the same subtle wrist accessories. The left hand stays in a stable supporting role; the right hand performs one simple demonstration at a time. Exactly two hands and two forearms. No bare hand, extra hand, third arm, duplicate hand, extra fingers, or changing gloves.

0.0–1.5 seconds: Stable POV full view of the product on the table.
1.5–3.2 seconds: The right hand gently turns or repositions the product once, only if the real product can move that way. The left hand steadies it.
3.2–5.5 seconds: Slowly move the camera closer to [CONFIRMED FEATURE]. The right hand indicates or touches the feature once without hiding it.
5.5–8.0 seconds: Hold a natural close view, then make a small smooth angle change to show [SECOND CONFIRMED FEATURE]. Keep the approach slow and do not pull the camera rapidly away.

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

### Imagem inicial para apresentação em mãos — óculos masculino preto

A análise quadro a quadro do clipe anterior mostrou o problema: em 0 s os óculos ainda estão apoiados na mesa e as mãos encostam perto das dobradiças; aos 2 e 4 s a mão direita mexe na haste/dobradiça; só por volta de 6 s a peça é erguida. O clipe não entrega a apresentação perto da lente. O prompt anterior mandava as mãos ficarem paradas e a câmera se aproximar, portanto contradizia a demonstração pedida.

Para o próximo teste, a imagem inicial já precisa mostrar os óculos erguidos e seguros pelas mãos. As duas hastes ficam totalmente abertas e não se movem durante o vídeo. O movimento vem de levar a armação inteira, como uma peça rígida, para perto da lente. Isso evita pedir articulação de dobradiça e levantamento no mesmo movimento.

```text
Create a photorealistic vertical 9:16 first-person POV opening frame for an 8-second product video. Use the attached product photo as the exact source of truth.

Show the same black sunglasses: broad angular rectangular wayfarer-style frame, thick black rims, dark lenses, black temples, and the small rectangular gold accent beside the hinge. Preserve the exact frame outline, lens shape, rim thickness, hinge placement, temple length and shape, gold accent, proportions, and finish. Do not redesign or add details.

The presenter is already holding the sunglasses at chest height, centered in front of the phone camera, with the front of the glasses facing the lens. Both temples are already fully open and remain open. The frame is held level as one rigid object. Exactly two tattooed male forearms and two hands, both wearing fitted black gloves and the same subtle wrist accessories. Each hand lightly supports one outer lower corner of the frame; fingers stay behind the frame and do not cover the lenses, bridge, or gold hinge. No fingers touch or pinch a hinge. Natural, secure grip with believable contact.

Use a bright room with soft window daylight and a light-oak table below. The black hard case and black cleaning cloth sit on the table in the background, secondary and unobtrusive. Camera is at a natural seated POV angle, focused on the complete sunglasses. This is a still opening pose: no movement, no opening or closing. No extra hands, arms, fingers, people, text, captions, graphics, or invented branding. Realistic phone photography, natural skin and fabric detail, accurate shadows.
```

### Prompt do vídeo — apresentação próxima dos óculos, sem mexer nas dobradiças

O movimento solicitado é físico: as mãos levam os óculos para perto da lente. A câmera permanece parada. O clipe anterior falhou nessa intenção porque recebeu instrução de mãos imóveis e movimento exclusivo de câmera. Não pedir abertura, fechamento, torção, rosqueamento nem rotação grande das hastes.

```text
8-second vertical 9:16 photorealistic POV product video. Start from the supplied image exactly. The same two black-gloved hands hold the same sunglasses from the opening frame. Keep the glasses rigid and unchanged: both temples stay fully open in the same position; never fold, unfold, twist, bend, or adjust them.

0–1.5 seconds: Hold the sunglasses steady, centered, front-facing, and fully visible at a comfortable viewing distance.
1.5–3.5 seconds: Both hands smoothly bring the entire sunglasses toward the phone lens in one slow, continuous movement. The hands visibly carry the product; the camera stays fixed. Keep the frame level and the grip on the outer lower corners.
3.5–5.5 seconds: Hold the glasses close to the lens so the full front frame and dark lenses are clearly visible and in focus. Do not let the hands cover the product.
5.5–6.5 seconds: While keeping the glasses close, make one very small, smooth wrist angle change of about 10 degrees to reveal the gold hinge detail and side profile. Move the whole frame as one rigid object; the temples do not move at the hinges.
6.5–8 seconds: Settle into a steady close view at that slight angle and hold until the end. No pull-back.

Natural hand speed and contact, stable focus, soft daylight, realistic shadows, believable phone-camera perspective. No camera zoom, no orbit, no rapid in-and-out movement, no side-to-side waving, no cuts, no transitions, no extra objects, no duplicated hands or fingers, no product morphing. No generated audio.
```

### Direção para o vídeo futuro

- Manter a duração em 8 segundos, vertical 9:16.
- Separar montagem e movimento: a imagem de abertura determina o produto, cenário, mãos e pegada; o prompt de vídeo descreve principalmente o movimento.
- Para óculos, validar primeiro a abertura de uma haste com a armação apoiada na mesa e a câmera fixa. Usar uma imagem inicial que mostre a mão já segurando a ponta da haste dobrada.
- Não pedir levantar, girar e aproximar os óculos no mesmo teste de abertura. Depois que a abertura sair consistente, fazer outro teste para a apresentação e o close.
- Se a imagem inicial e a ação pedida não mostrarem a mesma posição das mãos e das hastes, corrigir a imagem antes de gerar o vídeo.
- Tratar controles negativos como apoio, não como garantia. Priorizar pose inicial clara, uma ação principal e câmera fixa.

### Versão de repetição após “Audio generation failed”

A tela de erro diz que o áudio falhou, embora o prompt não peça trilha nem fala. A documentação do Flow diz que essa falha pode acontecer quando o Veo não gera áudio aceitável e recomenda tentar novamente ou testar outro prompt. Uma versão visual mais enxuta pode reduzir variáveis, mas não garante corrigir uma falha interna do áudio.

```text
Create an 8-second vertical 9:16 photorealistic POV product video using the supplied image as the exact first frame and the product reference as the source of truth.

Show the same black sunglasses: broad angular rectangular frame, thick black rims, dark lenses, black temples, and a small rectangular gold detail beside the hinge. Keep the shape, proportions, color, and finish unchanged. Keep the black case and cleaning cloth on the light-oak table.

Maintain the same two tattooed forearms and two black-gloved hands throughout. The left hand steadies the frame. The right hand unfolds the temples once, then lifts the glasses. No other hands or arms appear.

Begin with a steady view of the folded glasses on the table. The hands open the temples once and lift the glasses smoothly. Hold the glasses front-facing for a moment, then turn them slightly to show the side and gold hinge. Bring the glasses physically closer to the lens for a clear close-up; do not zoom the camera. Keep the close-up steady until the video ends.

Use natural hand movement, soft daylight, and realistic shadows. Preserve the same product in every frame. No sudden cuts, repeated movement, added objects, captions, or invented branding.
```

Se essa versão também retornar “Audio generation failed”, não interpretar como confirmação de que o prompt visual está errado: o Flow identifica essa mensagem como falha da etapa de áudio e informa que a tentativa será reembolsada. Usar a opção de vídeo silencioso nas configurações do projeto somente se ela estiver disponível nessa interface móvel; não instruir o usuário a procurar uma opção que não aparece no app.


## Controle de qualidade — teste POV de óculos no Flow (29/12/2026)

### Evidências do teste

- A imagem inicial usada no Flow já mostrava os dedos encostados na dobradiça e uma haste dobrada. Isso induz uma pegada que parece torcer ou rosquear os óculos quando o Veo inventa movimento entre quadros.
- O prompt que pedia abrir a haste terminou com os óculos sendo erguidos e a geometria da haste/armação alterada. Rejeitar esse resultado.
- Reduzir a ação para pequenos ajustes de dedos ainda fez as mãos passearem pela dobradiça, sem produzir uma demonstração clara. Rejeitar.
- Um prompt de movimento zero preservou a forma geral do produto, mas produziu um clipe quase estático e não entregou os closes nem a variação de ângulo. Não aprovar como vídeo de produto final.

### Regra atual para óculos no Veo 3.1 Lite

- A imagem de entrada determina se o vídeo começa em uma pose segura. Não usar uma imagem em que uma mão pinça a dobradiça, uma haste fica meio dobrada ou os óculos já parecem estar sendo torcidos.
- Antes de gerar o vídeo, criar uma imagem com a armação apoiada plana e estável, as duas hastes na posição final pretendida e as mãos ao lado do produto, sem agarrar dobradiças. A pose da imagem precisa ser visualmente clara e coerente.
- Não pedir abertura de haste, levantamento, rotação do produto e close no mesmo clipe. Para o modelo Lite, a articulação das hastes é uma fonte observada de deformação. Só testar abertura em separado se houver uma imagem inicial que mostre com precisão o estado de cada haste e o ponto de contato da mão.
- Evitar frases como “ajusta os dedos” ou “toca a dobradiça”: mesmo com a instrução de não torcer, o modelo movimentou os dedos sobre essa área.
- Buscar variedade por tomadas independentes e cortes explícitos no storyboard, em vez de empilhar rotações complexas numa única animação. Se o Flow não mantiver o produto fiel, reprovar a saída.

### Portão de aprovação antes de entregar

Revisar o clipe inteiro e amostras de quadros ao longo dos oito segundos. Reprovar se ocorrer qualquer um destes sinais: armação ou haste mudando de formato, dobradiça piscando/trocando de posição, mão/dedo extra, contato impossível, óculos levitando, movimento de rosqueamento, câmera dando salto, ou uma ação diferente da imagem e do prompt. Um clipe tecnicamente gerado não conta como aprovado. Não prometer ausência absoluta de defeitos: o Flow é probabilístico; apresentar somente um candidato que passe a revisão visual e registrar claramente qualquer limitação.


## Testes reais de Image-to-Video no Flow — 29/12/2026

Foram feitas três gerações no Veo 3.1 Lite, todas com 8 s, 9:16 e 720p, usando a mesma imagem-base (óculos deitados na mesa; duas mãos com luvas pretas repousando próximas). O ajuste do projeto para retornar vídeos sem áudio foi ativado.

### Resultados observados

1. **Levantar pela ponte + close**: as mãos ergueram a peça; na vista lateral uma haste mudou de posição sem uma abertura claramente executada. Reprovado.
2. **Apontar ao lado da dobradiça + câmera em arco**: o modelo fez as mãos pegarem a armação mesmo com instrução contrária; ao mudar a vista, houve sobreposição/ghosting e a haste ficou em posição incoerente. Reprovado.
3. **Câmera aproxima, mãos instruídas a ficar paradas**: o modelo ainda fez as duas mãos pegarem e levantarem os óculos. O close frontal das lentes e da dobradiça ficou legível e não apareceu mão extra, porém não houve variação lateral de ângulo e a ação contrariou o prompt. Não aprovar como entrega final quando a exigência for mãos paradas e ângulos variados.

### O que isso indica para o próximo teste

- Nesta imagem-base, as mãos visíveis perto da armação parecem induzir o Veo a iniciar a demonstração levantando os óculos, mesmo quando o prompt diz para deixá-las imóveis. Tratar isso como hipótese observada, não como causa comprovada.
- O prompt sozinho não controlou a ação das mãos. Corrigir primeiro a imagem-base: mãos mais afastadas da armação, fora da área imediata do produto, ou gerar um quadro sem mãos e introduzir uma única ação em separado.
- Não descrever o movimento como “push-in”/aproximação de câmera se a prioridade for evitar que o modelo interprete isso como pegar a peça. Testar uma única mudança por render.
- O close frontal do terceiro teste foi o trecho mais limpo. Para fazer um ângulo lateral, testar outra geração dedicada a uma pequena rotação da câmera ao redor do produto apoiado; não misturar com pegar ou abrir os óculos.
- A opção de vídeo sem áudio ficou ativada. A biblioteca do Flow marcou “Nenhum áudio gerado” no segundo clipe; o download desse clipe e do terceiro retornou metadado de faixa de áudio. Isso é uma inconsistência entre a interface e o arquivo; não declarar que o arquivo é silencioso sem conferir o áudio real.
- Três renders foram consumidos no novo perfil. Revalidar o saldo antes de continuar.



## Geração real no Flow — apresentação próxima dos óculos (29/12/2026)

- Criado em projeto novo, com os padrões de vídeo confirmados como Veo 3.1 Lite, 9:16 e uma saída. O Flow confirmou o custo de 10 créditos e a geração foi aprovada somente para esse render.
- Imagem inicial gerada no Flow: óculos já nas mãos, duas luvas pretas visíveis, armação de frente e acessórios sobre mesa clara.
- Revisão visual em quadros de 0 a 7 s: as mãos carregam a peça para a lente entre cerca de 2 e 4 s; a câmera não precisa fazer zoom. O close frontal fica nítido. Depois, o produto vira para um ângulo lateral mais forte do que os ~10° pedidos, mostrando haste e detalhe dourado até o fim.
- Nas amostras revisadas não apareceu mão extra nem deformação óbvia da armação. O movimento atende ao pedido de começar com o produto na mão e aproximá-lo, mas a rotação final é maior do que a instrução; próximo teste deve pedir um ângulo intermediário curto (cerca de 20°), sem chegar ao perfil lateral completo.
- O MP4 baixado tem 8 s, 720×1280, com uma faixa AAC de áudio. A faixa existe apesar da instrução para não gerar áudio; o conteúdo audível não foi verificado, portanto não rotular este arquivo como silencioso.
- Status: aprovado como primeiro teste de apresentação próxima; registrar a rotação excessiva e o áudio como limitações antes de usar como versão final de publicação.


## Geração real no Flow — segunda apresentação próxima (29/12/2026)

- Veo 3.1 Lite, 8 s, vertical 9:16, 720p. O quadro inicial mostra os óculos de frente, já nas duas mãos com luvas pretas.
- De 0 a 4 s, as mãos levam a armação para a lente num movimento contínuo. O close fica maior, mas mantém os óculos inteiros no quadro e legíveis.
- Entre 4 e 6 s, o apresentador vira a armação progressivamente. Aos 6–7 s, os óculos chegam a um perfil lateral quase completo. A armação não exibe deformação óbvia nas amostras, e não aparece uma mão adicional; porém, a rotação é maior do que a variação discreta solicitada.
- Status: reprovado como versão final. O close frontal funciona; o giro lateral forte no fim perde a apresentação frontal do produto e desobedece o limite de rotação.
- Próxima correção de prompt: eliminar qualquer instrução de “side profile”, “show the side” ou “angle change”. Manter as duas mãos segurando a armação pelos cantos inferiores e aproximando-a da lente. No close, manter a armação frontal e nivelada; permitir apenas uma inclinação mínima da peça (no máximo 5°), sem mudança para perfil. Terminar sustentando esse close frontal estável. O close deve vir do deslocamento físico das mãos com os óculos, não de zoom da câmera.
- Limite operacional: o Flow exibiu aviso de créditos esgotados após esta geração; não foi possível fazer outro ciclo de correção nesta conta.
- O arquivo MP4 contém faixa AAC; não foi feita validação perceptiva do áudio.
