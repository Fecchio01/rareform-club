#!/usr/bin/env python3
"""Lê páginas públicas de vídeos do TikTok e lista os produtos com marca de anúncio.

Só usa a biblioteca padrão do Python. Não faz login e não posta nada.
"""
import argparse
import csv
import json
import re
import sys
import time
import unicodedata
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

AGENTE = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
          "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
DADOS = re.compile(r'__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', re.S)
PUBLICOS = ("masculino", "feminino", "infantil", "unissex")
PALAVRAS = {
    "infantil": r"infantil|infantis|menin[ao]s?|bebes?|juvenil|kids",
    "unissex": r"unissex|unisex",
    "feminino": r"femin\w*|femen\w*|femnin\w*|mulher(?:es)?|vestidos?|blusinhas?|saias?|"
                r"rasteirinhas?|corset|babydoll|sutias?|plussizefeminino",
    "masculino": r"masculin\w*|homem|homens|cuecas?",
}


def simples(texto):
    texto = unicodedata.normalize("NFD", texto or "")
    return "".join(c for c in texto if unicodedata.category(c) != "Mn").lower()


def descobrir_publico(linha, legenda):
    """Devolve o público, ou None quando não dá para saber."""
    dado = simples(linha.get("publico")).strip()
    if dado in PUBLICOS:
        return dado
    # O nome do produto vale mais que a legenda. O @ de quem postou não conta.
    for texto in (linha.get("nome"), legenda):
        texto = re.sub(r"@\S+", " ", simples(texto))
        achados = [p for p, regra in PALAVRAS.items()
                   if re.search(rf"\b(?:{regra})\b|#\w*(?:{regra})", texto)]
        for especial in ("infantil", "unissex"):
            if especial in achados:
                return especial
        if len(achados) == 1:
            return achados[0]
        if achados:
            return None  # fala dos dois: a pessoa confere
    return None


def ler_video(linha):
    url = (linha.get("video") or "").strip()
    partes = urlsplit(url)
    host = partes.hostname or ""
    if partes.scheme != "https" or not (host == "tiktok.com" or host.endswith(".tiktok.com")):
        return {**linha, "erro": "não é um link https do TikTok"}
    erro = ""
    for tentativa in range(2):
        try:
            pedido = urllib.request.Request(url, headers={"User-Agent": AGENTE})
            with urllib.request.urlopen(pedido, timeout=20) as resposta:
                pagina = resposta.read().decode("utf-8", "replace")
            dados = json.loads(DADOS.search(pagina)[1])["__DEFAULT_SCOPE__"]
            item = dados["webapp.video-detail"]["itemInfo"]["itemStruct"]
            if "isAd" not in item:
                return {**linha, "erro": "a página não trouxe a marca de anúncio"}
            legenda = item.get("desc") or ""
            return {**linha, "anuncio": bool(item["isAd"]), "legenda": legenda,
                    "views": int((item.get("stats") or {}).get("playCount") or 0),
                    "publico_final": descobrir_publico(linha, legenda)}
        except (OSError, TypeError, KeyError, ValueError) as falha:
            erro = f"não consegui ler ({type(falha).__name__})"
            if tentativa == 0:
                time.sleep(1)
    return {**linha, "erro": erro}


def agrupar(videos):
    """Junta os vídeos do mesmo produto e põe os mais anunciados na frente."""
    grupos = {}
    for v in videos:
        link = (v.get("produto") or "").strip()
        codigo = re.search(r"/product/(?:[^/?]+/)?(\d+)", link)
        chave = codigo[1] if codigo else (link or v["video"])
        grupos.setdefault(chave, []).append(v)
    saida = []
    for lista in grupos.values():
        marcados = [v for v in lista if v["anuncio"]]
        if not marcados:
            continue
        maior = max(marcados, key=lambda v: v["views"])
        saida.append({
            "nome": next((v["nome"] for v in lista if v.get("nome")), "") or
                    " ".join(maior["legenda"].split())[:90] or "(sem nome: abrir o vídeo)",
            "produto": maior.get("produto") or "",
            "video": maior["video"],
            "videos_com_anuncio": len(marcados),
            "videos_lidos": len(lista),
            "views": sum(v["views"] for v in marcados),
            "venda_informada": maior.get("valor_no_post") or "",
        })
    return sorted(saida, key=lambda p: (-p["videos_com_anuncio"], -p["views"]))


def mostrar(titulo, produtos, quantos):
    print(f"\n{titulo} ({len(produtos)})")
    for n, p in enumerate(produtos[:quantos], 1):
        print(f"{n}. {p['nome']}")
        print(f"   vídeos com anúncio: {p['videos_com_anuncio']} de {p['videos_lidos']} lidos"
              f" | views: {p['views']:,}".replace(",", "."))
        if p["venda_informada"]:
            print(f"   venda informada pela lista, sem comprovação: {p['venda_informada']}")
        print(f"   vídeo: {p['video']}")
        if p["produto"]:
            print(f"   produto: {p['produto']}")


def main():
    for fluxo in (sys.stdout, sys.stderr):
        fluxo.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("links", nargs="*", help="links de vídeos do TikTok")
    a.add_argument("--lista", help="CSV com a coluna video")
    a.add_argument("--publico", choices=PUBLICOS + ("todos",), default="todos")
    a.add_argument("--busca", default="", help="palavra do produto, como calça")
    a.add_argument("--desde", default="", help="AAAA-MM-DD, pela coluna data_do_post")
    a.add_argument("--quantos", type=int, default=10)
    a.add_argument("--json", action="store_true")
    o = a.parse_args()

    linhas = [{"video": link} for link in o.links]
    if o.lista:
        with open(o.lista, encoding="utf-8-sig", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            if "video" not in (leitor.fieldnames or []):
                a.error("a lista precisa ter a coluna video")
            linhas += [r for r in leitor
                       if not o.desde or (r.get("data_do_post") or "") >= o.desde]
    linhas = list({r["video"]: r for r in linhas if r.get("video")}.values())
    if not linhas:
        a.error("passe links ou uma lista com vídeos")

    # Poucos pedidos por vez, para não pesar no site.
    with ThreadPoolExecutor(3) as fila:
        lidos = list(fila.map(ler_video, linhas))
    falhas = [v for v in lidos if v.get("erro")]
    bons = [v for v in lidos if not v.get("erro")]
    marcados = sum(v["anuncio"] for v in bons)
    if o.busca:
        termo = simples(o.busca)
        bons = [v for v in bons if termo in simples(f"{v.get('nome') or ''} {v['legenda']}")]
    certos = agrupar([v for v in bons if o.publico in ("todos", v["publico_final"])])
    duvida = [] if o.publico == "todos" else agrupar([v for v in bons if not v["publico_final"]])

    if o.json:
        print(json.dumps({"produtos": certos[:o.quantos], "publico_nao_identificado": duvida,
                          "falhas": [{"video": v["video"], "erro": v["erro"]} for v in falhas]},
                         ensure_ascii=False, indent=2))
    else:
        print(f"Vídeos lidos: {len(lidos) - len(falhas)} de {len(lidos)}."
              f" Com marca de anúncio: {marcados}.")
        mostrar(f"Produtos com anúncio, público {o.publico}", certos, o.quantos)
        if duvida:
            mostrar("Público não identificado, conferir antes de usar", duvida, o.quantos)
        for v in falhas:
            print(f"Não lido: {v['video']} ({v['erro']})")
        print("\nA marca indica vídeo impulsionado; não prova que o anúncio está no ar hoje.")
    return 1 if len(falhas) == len(lidos) else 0


if __name__ == "__main__":
    sys.exit(main())
