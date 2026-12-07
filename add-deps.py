# -*- coding: utf-8 -*-
"""Inyecta el campo dependeDe en data-entregables.json y valida que no haya ciclos.

Uso:  python add-deps.py
"""
import json
import sys

DEPS = {
    # --- Bloque 0: gestión ---
    "D-01": [],
    "D-02": ["D-01"],
    "D-03": ["D-02"],
    "D-04": ["D-01"],
    "D-05": ["D-01"],

    # --- Bloque 1: informe formal ---
    "D-10": ["D-11", "D-12", "D-13"],
    "D-11": [],
    "D-12": ["D-11"],
    "D-13": ["D-40"],

    # --- Bloque 2: Scrum ---
    "D-20": ["D-11", "D-12"],
    "D-21": ["D-20"],
    "D-22": ["D-21"],
    "D-23": ["D-22"],
    "D-24": ["D-23"],
    "D-25": ["D-24"],
    "D-26": ["D-20"],
    "D-27": ["D-22", "D-25"],
    "D-28": ["D-22", "D-25"],

    # --- Bloque 3: técnico ---
    "D-30": [],
    "D-31": ["D-33"],
    "D-32": ["D-31", "D-33"],
    "D-33": [],
    "D-34": ["D-30"],
    "D-35": [],
    "D-36": [],
    "D-37": ["D-35", "D-36"],
    "D-38": [],
    "D-39": ["D-20", "D-34"],
    "D-40": ["D-39"],
    "D-41": ["D-36"],
    "D-42": ["D-30"],

    # --- Bloque 4: Watson ---
    "D-50": ["D-20", "D-34"],
    "D-51": ["D-50", "D-34"],
    "D-52": ["D-50"],
    "D-53": ["D-51"],
    "D-54": ["D-50"],

    # --- Bloque 5: exposición ---
    "D-60": ["D-70", "D-53"],
    "D-61": ["D-60"],
    "D-62": ["D-36", "D-63"],
    "D-63": ["D-36"],
    "D-64": ["D-60", "D-61", "D-62"],

    # --- Bloque 6: entrega final ---
    "D-70": ["D-10", "D-13"],
    "D-71": ["D-70", "D-36", "D-60"],
    "D-72": ["D-70"],
}


def validar(E, deps):
    ids = {e["id"] for e in E}
    errs = []

    if set(deps) != ids:
        errs.append(f"faltan o sobran ids: {set(deps) ^ ids}")

    for k, vs in deps.items():
        for v in vs:
            if v not in ids:
                errs.append(f"{k} depende de un id inexistente: {v}")
            if v == k:
                errs.append(f"{k} se depende a si mismo")

    # deteccion de ciclos por DFS
    estado = {}

    def visitar(n, camino):
        if estado.get(n) == 1:
            errs.append("ciclo: " + " -> ".join(camino + [n]))
            return
        if estado.get(n) == 2:
            return
        estado[n] = 1
        for m in deps.get(n, []):
            visitar(m, camino + [n])
        estado[n] = 2

    for n in deps:
        visitar(n, [])
    return errs


def main():
    E = json.load(open("data-entregables.json", encoding="utf-8"))

    errs = validar(E, DEPS)
    if errs:
        print("ERRORES:")
        for e in errs:
            print("  ", e)
        sys.exit(1)

    for e in E:
        e["dependeDe"] = DEPS[e["id"]]

    json.dump(E, open("data-entregables.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    raices = [i for i, v in DEPS.items() if not v]
    print("ok | entregables:", len(E))
    print("sin dependencias:", len(raices), "->", ", ".join(raices))
    print("con dependencias:", len(E) - len(raices))
    total = sum(len(v) for v in DEPS.values())
    print("enlaces de dependencia:", total)


if __name__ == "__main__":
    main()
