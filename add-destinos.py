# -*- coding: utf-8 -*-
"""Añade el campo destino (ruta en docs/) a cada entregable.

Uso:  python add-destinos.py
"""
import json
import re
import unicodedata

BLOQUES = {
    0: "00-gestion",
    1: "01-informe",
    2: "02-scrum",
    3: "03-tecnico",
    4: "04-watson",
    5: "05-exposicion",
    6: "06-entrega-final",
}


def slug(texto):
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-z0-9]+", "-", t)
    return t.strip("-")


def main():
    E = json.load(open("data-entregables.json", encoding="utf-8"))

    for e in E:
        carpeta = f"{e['id']}-{slug(e['nombre'])}"
        e["destino"] = f"docs/{BLOQUES[e['bloque']]}/{carpeta}/"

    json.dump(E, open("data-entregables.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    print("destinos asignados:", sum(1 for e in E if e.get("destino")))
    for e in E[:3]:
        print(f"  {e['id']} -> {e['destino']}")


if __name__ == "__main__":
    main()
