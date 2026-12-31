---
name: produtos-com-anuncio
description: Procura os produtos do TikTok Shop com mais sinal de anúncio e deixa a pessoa escolher masculino, feminino, infantil ou unissex. Usar quando pedirem "procura produto com anúncio", "o que os vendedores estão anunciando", "acha produto fácil de vender", "produto masculino com anúncio" ou "produto feminino com anúncio".
---

# Produtos com anúncio

Acha produtos cujos vídeos têm marca de anúncio no TikTok, confere comissão e estoque e entrega os melhores para a pessoa escolher.

## 1. Perguntar só o que faltar

- **Público:** masculino, feminino, infantil, unissex ou todos.
- **Quantos:** 3, se a pessoa não disser.
- **Tipo de peça:** opcional (calça, conjunto, tênis).

Se o pedido já disser ("3 masculinos com anúncio"), não perguntar de novo.

## 2. Juntar os vídeos candidatos

Usar a primeira fonte que existir:

1. **Lista da pessoa:** planilha CSV ou links de vídeos campeões que ela já tem.
2. **Busca no TikTok:** no navegador da pessoa, com a conta dela, procurar o tipo de peça e o público (por exemplo, "conjunto masculino tiktok shop"). Guardar os links de uns 20 a 40 vídeos com carrinho e o link do produto quando aparecer.

O CSV precisa da coluna `video`. As outras são opcionais: `produto` (link), `nome`, `publico`, `data_do_post`, `valor_no_post`. Lista paga ou de grupo fechado fica no computador: **este repositório é público, não subir a lista**.

## 3. Rodar a conferência

```
python .claude/skills/produtos-com-anuncio/scripts/procurar.py --lista lista.csv --publico masculino --quantos 10
```

Também aceita links soltos (`procurar.py --publico feminino LINK LINK`), `--desde AAAA-MM-DD` e `--busca calça`. Não precisa de login nem gasta crédito.

O resultado vem em ordem: produtos com mais vídeos marcados primeiro e, no empate, mais views. O público sai da coluna `publico`, do nome e da legenda. O que não dá para saber vai para "público não identificado": abrir o vídeo ou o produto e decidir, nunca chutar.

Para saber se um produto é **muito** anunciado, procurar o nome dele no TikTok, juntar os outros vídeos com o mesmo link em `produto` e rodar de novo. Um vídeo marcado é só um indício.

## 4. Conferir comissão e estoque

Na [vitrine do TikTok Shop](https://shop.tiktok.com/streamer/showcase/product/list), com a conta da pessoa: "Adicionar novos produtos", colar o link, "URLs de produtos", anotar preço, comissão e estoque, e **Cancelar**. Um link por vez, porque o novo substitui o anterior.

Descartar produto que não é de afiliado, esgotado ou com pouco estoque. Se aparecer quebra-cabeça ou login, quem resolve é a pessoa.

## 5. Entregar

Tabela com produto, preço, comissão, estoque, views e link do vídeo. Dizer qual faria primeiro e por quê, contando também se a peça combina com a conta.

Só adicionar à vitrine se a pessoa pedir. O botão "Adicionar produtos" pode incluir o aceite do termo de parceria com criadores: avisar antes.

## O que dizer com honestidade

- A marca vem do campo `isAd` da página do vídeo. O TikTok não explica esse campo. Ele indica vídeo impulsionado, **não prova que o anúncio está no ar hoje** nem quanto foi gasto.
- Anúncio não garante venda. Num teste com 72 vídeos campeões de dezembro de 2026, 50 tinham a marca e a venda informada foi só um pouco maior.
- A Central de Criativos do TikTok mostra poucos anúncios de produto do Brasil. A biblioteca de anúncios do TikTok não cita o Brasil.
