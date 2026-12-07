# -*- coding: utf-8 -*-
"""Genera index.html desde data-entregables.json.

Uso:  python build.py
"""
import json
import html
from collections import Counter, OrderedDict

DATA = json.load(open("data-entregables.json", encoding="utf-8"))

BLOQUES = OrderedDict([
    (0, ("Gestión del proyecto", "Documentos que sostienen la viabilidad y la decisión.", "viabilidad")),
    (1, ("Informe formal", "La parte que se califica con ocho puntos y donde más fácil se pierde nota.", "8 puntos")),
    (2, ("Artefactos Scrum", "Product Backlog, releases, sprints y evidencias de avance.", "AT1 · AT2 · AT3")),
    (3, ("Entregables técnicos", "Arquitectura, datos, API, pruebas, CI y seguridad.", "12 puntos")),
    (4, ("Watson Assistant", "Diseño, integración, exportación y evidencia del asistente.", "6 puntos")),
    (5, ("Exposición", "PPT, guion, video de respaldo y ensayos.", "40 % de la nota")),
    (6, ("Entrega final", "Consolidado, paquete digital y anexos.", "requisito")),
])

ESTADO_LABEL = {
    "hecho": ("Listo", "has"),
    "parcial": ("Parcial", "part"),
    "falta": ("Pendiente", "miss"),
}

# --------------------------------------------------------------------------
# Línea de tiempo: una etapa por nivel del grafo de dependencias.
# Los niveles se calculan solos; aquí solo se les pone nombre y contexto.
# --------------------------------------------------------------------------
ETAPAS = {
    0: {
        "titulo": "Las raíces",
        "nota": "Siete entregables que no esperan a nadie. Se pueden atacar hoy mismo, en paralelo.",
    },
    1: {
        "titulo": "Se abre la primera rama",
        "nota": "El diagnóstico ya está, así que se derivan los objetivos y la ficha. La arquitectura y la base abre el modelo de datos. La aplicación abre manual, CI y datos de demo.",
    },
    2: {
        "titulo": "Viabilidad y backlog",
        "nota": "El primer cuello de botella real: el Product Backlog. Sin él no arrancan los sprints ni las pruebas ni el asistente.",
    },
    3: {
        "titulo": "Tres frentes a la vez",
        "nota": "Del backlog salen los sprints y las pruebas. De la API sale el diseño del asistente. Son ramas independientes: se pueden trabajar en paralelo.",
    },
    4: {
        "titulo": "Ejecución en cuatro frentes",
        "nota": "Se ejecutan las pruebas, avanzan los sprints y se construye el asistente. Aquí se concentra el trabajo técnico.",
    },
    5: {
        "titulo": "Primeras conclusiones",
        "nota": "Las pruebas ya corridas permiten redactar conclusiones. El tercer sprint avanza y el bot empieza a dar evidencia.",
    },
    6: {
        "titulo": "El informe toma forma",
        "nota": "Con conclusiones y cuarto sprint llega el primer borrador del informe y el cierre del tablero.",
    },
    7: {
        "titulo": "Consolidación",
        "nota": "El informe se consolida y los sprints cierran. Todo lo anterior converge aquí.",
    },
    8: {
        "titulo": "Cierre de Scrum y arranque de la exposición",
        "nota": "Últimos informes de avance, evidencia de ceremonias y numeración de anexos. Nace el PPT.",
    },
    9: {
        "titulo": "Guion y paquete",
        "nota": "El PPT se convierte en guion del orador y en paquete de entrega digital.",
    },
    10: {
        "titulo": "Último eslabón",
        "nota": "El ensayo cronometrado. Nada puede ocurrir antes: necesita PPT, guion y video de respaldo.",
    },
}

# Ruta crítica: la cadena más larga del grafo.
RUTA_CRITICA = ["D-11", "D-12", "D-20", "D-39", "D-40", "D-13",
                "D-10", "D-70", "D-60", "D-61", "D-64"]

def esc(t):
    return html.escape(str(t), quote=True)


def enlaces_dep(ids, porid, base=""):
    """Devuelve HTML con los ids enlazados a su fila, o el sello de raíz.

    base: prefijo del enlace. Vacío dentro del inventario, "index.html"
    cuando se genera otra página que no contiene las filas.
    """
    if not ids:
        return '<span class="state has">Sin dependencias</span>'
    partes = []
    for i in ids:
        nombre = porid[i]["nombre"] if i in porid else i
        partes.append(
            f'<a href="{base}#r{i}" title="{esc(nombre)}" class="dep">{i}</a>')
    return " ".join(partes)


def build_timeline(porid, niveles, inv):
    """Línea de tiempo por etapas. Devuelve HTML."""
    por_nivel = {}
    for i, nv in niveles.items():
        por_nivel.setdefault(nv, []).append(i)

    total = len(por_nivel)
    out = [f"""
  <section id="linea-tiempo">
    <div class="sec-head"><span class="sec-num">02</span><h2>Línea de tiempo</h2></div>

    <p>
      El proyecto completo en <strong>{total} etapas</strong>. Cada etapa agrupa entregables que pueden
      hacerse a la vez porque comparten los mismos prerequisitos. Cuando dentro de una etapa hay
      entregables que van uno detrás de otro, se marcan como secuencia. Los de la ruta crítica van en
      rojo: son los que, si se retrasan, retrasan todo lo demás.
    </p>

    <div class="legend">
      <span><i class="l-root"></i> Se puede hacer en paralelo</span>
      <span><i class="l-crit"></i> En la ruta crítica</span>
      <span><i class="l-done"></i> Ya está listo</span>
    </div>

    <ol class="timeline">"""]

    for nv in sorted(por_nivel):
        ids = sorted(por_nivel[nv])
        info = ETAPAS.get(nv, {"titulo": f"Etapa {nv}", "nota": ""})
        es_crit = any(i in RUTA_CRITICA for i in ids)

        out.append(f"""
      <li class="tl-stage{' on-path' if es_crit else ''}">
        <span class="tl-marker" aria-hidden="true">{nv}</span>
        <div class="tl-body">
          <h3>{esc(info['titulo'])}</h3>
          <span class="tl-when">Etapa {nv} de {total - 1} · {len(ids)} entregable{'s' if len(ids) != 1 else ''}</span>
          <p class="tl-note">{esc(info['nota'])}</p>
          <div class="tl-items">""")

        for i in ids:
            d = porid[i]
            label, _ = ESTADO_LABEL[d["estado"]]
            clases = ["tl-item"]
            if i in RUTA_CRITICA:
                clases.append("crit")
            if d["estado"] == "hecho":
                clases.append("done")
            out.append(
                f'\n            <a class="{" ".join(clases)}" href="#r{i}" '
                f'title="{esc(d["nombre"])} — {label}">'
                f'<b>{i}</b> {esc(d["nombre"])}</a>')

        out.append("""
          </div>
        </div>
      </li>""")

    out.append("""
    </ol>
""")

    # Rutas que se leen seguidas
    out.append("""
    <h3>Las tres cadenas que se leen de corrido</h3>
    <p class="small muted">
      Dentro del grafo hay secuencias donde cada entregable espera exactamente al anterior y nadie más
      lo usa. Se pueden planificar como un bloque: empieza el primero y siguen los demás en orden.
    </p>

    <div class="table-shell">
      <table>
        <thead>
          <tr><th scope="col">Secuencia</th><th scope="col">Entregables en orden</th><th scope="col" class="num">Eslabones</th></tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Los cuatro sprints</th>
            <td class="deps-cell">D-21 → D-22 → D-23 → D-24 → D-25</td>
            <td class="num">5</td>
          </tr>
          <tr>
            <th scope="row">Pruebas</th>
            <td class="deps-cell">D-39 → D-40</td>
            <td class="num">2</td>
          </tr>
          <tr>
            <th scope="row">Asistente</th>
            <td class="deps-cell">D-51 → D-53</td>
            <td class="num">2</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="callout rule">
      <span class="label">La ruta más larga del proyecto</span>
      <p>
        Once eslabones encadenados, de <strong>D-11</strong> a <strong>D-64</strong>. Es la secuencia que
        fija el plazo mínimo: aunque todo lo demás estuviera listo, estos once no se pueden comprimir
        porque cada uno necesita el anterior cerrado.
      </p>
      <p class="deps-cell" style="margin-top:.5rem;font-size:.78rem">
        D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64
      </p>
    </div>
  </section>
""")
    return "".join(out)


def calcular_niveles(porid):
    deps = {d["id"]: d.get("dependeDe", []) for d in porid.values()}
    niv = {}

    def nivel(i):
        if i in niv:
            return niv[i]
        if not deps[i]:
            niv[i] = 0
            return 0
        niv[i] = 1 + max(nivel(d) for d in deps[i])
        return niv[i]

    for i in deps:
        nivel(i)
    return niv


def slug(t):
    return (t.lower().replace(" ", "-")
            .replace("á", "a").replace("é", "e").replace("í", "i")
            .replace("ó", "o").replace("ú", "u").replace("ñ", "n")
            .replace(":", "").replace(",", "").replace(".", ""))


def head(titulo, desc, activo):
    nav = []
    for href, label, key in [
        ("index.html", "Entregables", "entregables"),
    ]:
        cur = ' aria-current="page"' if key == activo else ""
        nav.append(f'      <a href="{href}"{cur}>{label}</a>')
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="stylesheet" href="assets/estilos.css">
</head>
<body>
<div class="page">

<header class="topbar">
  <div class="wrap">
    <a class="brand" href="index.html">Servitec<span> / </span>Proyecto Integrador</a>
    <nav class="topnav" aria-label="Navegación principal">
{chr(10).join(nav)}
    </nav>
  </div>
</header>

<main>"""


def pie(actual):
    return f"""
</main>

<footer class="site">
  <div class="wrap">
    <p><strong>Servitec</strong> · Proyecto Integrador · Cibertec, ciclo 6.</p>
    <p>Fuente canónica: SERVITEC_Informe_Final_Grupo10.docx. Estado: {actual}.</p>
  </div>
</footer>

</div>
</body>
</html>
"""


# ==========================================================================
# Página 1: inventario de entregables
# ==========================================================================
def build_index():
    tot = Counter(d["estado"] for d in DATA)
    n = len(DATA)
    porid = {d["id"]: d for d in DATA}
    niveles = calcular_niveles(porid)
    raices = [i for i, v in porid.items() if not v.get("dependeDe")]
    total_enlaces = sum(len(d.get("dependeDe", [])) for d in DATA)

    out = [head(
        "Entregables · Servitec",
        "Los 44 entregables del Proyecto Integrador: 7 listos, 12 parciales y 25 pendientes, con el detalle de qué falta en cada uno.",
        "entregables")]

    out.append(f"""
<div class="wrap hero">
  <p class="eyebrow">Inventario completo</p>
  <h1>Los 44 entregables</h1>
  <p class="lede">
    Todo lo que el curso califica, cruzado contra lo que Servitec ya tiene. Siete están listos y se
    pueden cerrar sin trabajo nuevo. Doce existen a medias y en varios casos solo esperan la evidencia
    que el propio informe declara pendiente. Veinticinco hay que producirlos desde cero, y ahí se
    concentran los artefactos Scrum y Watson Assistant.
  </p>
  <ul class="chips">
    <li class="chip"><span class="state has">{tot['hecho']}</span> listos</li>
    <li class="chip"><span class="state part">{tot['parcial']}</span> parciales</li>
    <li class="chip"><span class="state miss">{tot['falta']}</span> pendientes</li>
    <li class="chip">{n} en total</li>
    <li class="chip">{len(raices)} sin dependencias</li>
  </ul>
  <p style="margin-top:1.3rem">
    <a class="chip" href="#linea-tiempo" style="text-decoration:none">Ver la línea de tiempo ↓</a>
    <a class="chip" href="#dependencias" style="text-decoration:none">Mapa de dependencias ↓</a>
  </p>
</div>

<div class="wrap">

  <div class="callout rule">
    <span class="label">Cómo leer el estado</span>
    <p>
      <span class="state has">Listo</span> significa que el material existe y cumple el criterio.
      <span class="state part">Parcial</span> significa que existe pero no completo: falta una cifra, una
      evidencia o un reencuadre. <span class="state miss">Pendiente</span> significa que hay que
      producirlo desde cero. Cada fila lleva en la última columna qué hacer con ella.
    </p>
  </div>

  <div class="callout warn">
    <span class="label">Las dependencias mandan</span>
    <p>
      La columna <strong>Depende de</strong> no es decorativa: dice qué tiene que estar cerrado antes de
      empezar. Siete entregables no dependen de nadie y se pueden atacar hoy mismo. Los otros
      {n - len(raices)} esperan a alguien. Hay {total_enlaces} enlaces de dependencia en total, sin
      ningún ciclo.
    </p>
  </div>
""")

    n_etapas = len(set(niveles.values()))

    # resumen por bloque
    out.append("""
  <section id="resumen">
    <div class="sec-head"><span class="sec-num">01</span><h2>Resumen por bloque</h2></div>

    <div class="table-shell">
      <table>
        <caption>La suma por columna cuadra con el total de 44 en cada eje.</caption>
        <thead>
          <tr>
            <th scope="col">Bloque</th>
            <th scope="col" class="num">Total</th>
            <th scope="col" class="num">Listo</th>
            <th scope="col" class="num">Parcial</th>
            <th scope="col" class="num">Pendiente</th>
            <th scope="col">Peso</th>
          </tr>
        </thead>
        <tbody>""")

    t = [0, 0, 0, 0]
    for b, (nombre, desc, peso) in BLOQUES.items():
        items = [d for d in DATA if d["bloque"] == b]
        c = Counter(d["estado"] for d in items)
        row = [len(items), c["hecho"], c["parcial"], c["falta"]]
        t = [a + x for a, x in zip(t, row)]
        out.append(
            f'\n          <tr><th scope="row"><a href="#b{b}">{nombre}</a></th>'
            f'<td class="num">{row[0]}</td><td class="num">{row[1]}</td>'
            f'<td class="num">{row[2]}</td><td class="num">{row[3]}</td>'
            f'<td>{esc(peso)}</td></tr>')

    out.append(f"""
        </tbody>
        <tfoot>
          <tr><th scope="row">Total</th><td class="num"><strong>{t[0]}</strong></td>
          <td class="num"><strong>{t[1]}</strong></td><td class="num"><strong>{t[2]}</strong></td>
          <td class="num"><strong>{t[3]}</strong></td><td></td></tr>
        </tfoot>
      </table>
    </div>

    <div class="stats">
      <div><span class="n">{t[1]}</span><span class="k">Listos</span></div>
      <div><span class="n">{t[2]}</span><span class="k">Parciales</span></div>
      <div><span class="n">{t[3]}</span><span class="k">Pendientes</span></div>
      <div><span class="n">{n_etapas}</span><span class="k">Etapas del plan</span></div>
    </div>
  </section>
""")

    # linea de tiempo: el plan unico
    inv = {i: [] for i in porid}
    for i, d in porid.items():
        for dep in d.get("dependeDe", []):
            inv[dep].append(i)
    out.append(build_timeline(porid, niveles, inv))

    # detalle por bloque
    out.append("""
  <section id="detalle">
    <div class="sec-head"><span class="sec-num">03</span><h2>Detalle, bloque por bloque</h2></div>
""")

    for b, (nombre, desc, peso) in BLOQUES.items():
        items = [d for d in DATA if d["bloque"] == b]
        c = Counter(d["estado"] for d in items)
        out.append(f"""
  <h3 id="b{b}">Bloque {b} · {esc(nombre)}</h3>
  <p class="small muted">{esc(desc)} · {len(items)} entregables · {c['hecho']} listos, {c['parcial']} parciales, {c['falta']} pendientes.</p>

  <div class="table-shell">
    <table>
      <thead>
        <tr>
          <th scope="col">ID</th>
          <th scope="col">Entregable</th>
          <th scope="col">Estado</th>
          <th scope="col">Depende de</th>
          <th scope="col">Qué hay y qué falta</th>
          <th scope="col">Momento</th>
        </tr>
      </thead>
      <tbody>""")

        for d in items:
            label, cls = ESTADO_LABEL[d["estado"]]
            detalle = []
            if d["donde"]:
                detalle.append(
                    f'<span style="display:block"><strong>Ya existe:</strong> {esc(d["donde"])}</span>')
            if d["falta"]:
                detalle.append(
                    f'<span style="display:block;margin-top:.25rem"><strong>Falta:</strong> {esc(d["falta"])}</span>')
            if d.get("destino"):
                detalle.append(
                    f'<span class="destino" style="display:block;margin-top:.35rem"><strong>Va en:</strong> <code>{esc(d["destino"])}</code></span>')
            if not detalle:
                detalle.append("Cerrado. No requiere trabajo adicional.")
            out.append(
                f'\n          <tr id="r{d["id"]}"><td class="num">{d["id"]}</td>'
                f'<th scope="row">{esc(d["nombre"])}<span class="small muted" style="display:block;font-weight:400">Nivel {niveles[d["id"]]} de la cadena</span></th>'
                f'<td><span class="state {cls}">{label}</span></td>'
                f'<td class="deps-cell">{enlaces_dep(d.get("dependeDe", []), porid)}</td>'
                f'<td class="small">{"".join(detalle)}</td>'
                f'<td class="num">{d["momento"]}</td></tr>')

        out.append("""
      </tbody>
    </table>
  </div>
""")

    out.append("""
  </section>

  <section id="dependencias">
    <div class="sec-head"><span class="sec-num">04</span><h2>Mapa de dependencias</h2></div>

    <p>
      El grafo completo del proyecto: siete raíces que no esperan a nadie, once niveles de cadena
      y cincuenta y cuatro enlaces. Ningún ciclo. Las raíces son el punto de arranque real.
    </p>
""")

    # raices
    out.append(f"""
    <h3>Las {len(raices)} raíces: no dependen de nadie</h3>
    <p class="small muted">Se pueden atacar hoy mismo, sin esperar a otro entregable.</p>

    <div class="table-shell">
      <table>
        <thead>
          <tr><th scope="col">ID</th><th scope="col">Entregable</th><th scope="col">Estado</th><th scope="col">Desbloquea a</th></tr>
        </thead>
        <tbody>""")

    inv = {i: [] for i in porid}
    for i, d in porid.items():
        for dep in d.get("dependeDe", []):
            inv[dep].append(i)

    for i in raices:
        d = porid[i]
        label, cls = ESTADO_LABEL[d["estado"]]
        bloquea = inv[i]
        out.append(
            f'\n          <tr><td class="num">{i}</td>'
            f'<th scope="row">{esc(d["nombre"])}</th>'
            f'<td><span class="state {cls}">{label}</span></td>'
            f'<td class="deps-cell">{enlaces_dep(bloquea, porid) if bloquea else "—"}</td></tr>')

    out.append("""
        </tbody>
      </table>
    </div>
""")

    # cadenas por nivel
    out.append("""
    <h3>Los once niveles de la cadena</h3>
    <p class="small muted">
      Nivel cero son las raíces. Cada nivel siguiente solo se puede empezar cuando el anterior está
      cerrado. Un solo entregable llega al nivel diez: es el último de toda la cadena.
    </p>

    <div class="table-shell">
      <table>
        <thead>
          <tr><th scope="col" class="num">Nivel</th><th scope="col" class="num">Cantidad</th><th scope="col">Entregables</th></tr>
        </thead>
        <tbody>""")

    por_nivel = {}
    for i, nv in niveles.items():
        por_nivel.setdefault(nv, []).append(i)

    for nv in sorted(por_nivel):
        ids_nv = sorted(por_nivel[nv])
        out.append(
            f'\n          <tr><td class="num">{nv}</td><td class="num">{len(ids_nv)}</td>'
            f'<td class="deps-cell">{enlaces_dep(ids_nv, porid)}</td></tr>')

    out.append("""
        </tbody>
      </table>
    </div>
""")

    # entregables que mas desbloquean
    criticos = sorted(
        [(i, len(v)) for i, v in inv.items() if v], key=lambda x: -x[1])[:6]

    out.append("""
    <h3>Los que más desbloquean</h3>
    <p class="small muted">
      Si hay que priorizar, se priorizan estos: cerrar uno de ellos habilita varios de golpe.
    </p>

    <div class="table-shell">
      <table>
        <thead>
          <tr><th scope="col">ID</th><th scope="col">Entregable</th><th scope="col" class="num">Desbloquea</th><th scope="col">A cuáles</th></tr>
        </thead>
        <tbody>""")

    for i, cnt in criticos:
        d = porid[i]
        out.append(
            f'\n          <tr><td class="num">{i}</td>'
            f'<th scope="row">{esc(d["nombre"])}</th>'
            f'<td class="num">{cnt}</td>'
            f'<td class="deps-cell">{enlaces_dep(inv[i], porid)}</td></tr>')

    out.append("""
        </tbody>
      </table>
    </div>

    <div class="callout">
      <span class="label">Lo que revela el grafo</span>
      <p>
        <strong>D-36 Aplicación desarrollada</strong> es el que más desbloquea: cinco entregables
        dependen de él. Pero ya está listo, así que en la práctica no bloquea nada. El cuello de botella
        real es <strong>D-20 Product Backlog</strong>, que desbloquea cuatro y está pendiente: sin él no
        arrancan los sprints, ni las pruebas, ni el diseño del asistente.
      </p>
      <p>
        Y el último de la cadena es <strong>D-64 Ensayo cronometrado</strong>, en el nivel diez. Tiene
        sentido: no se puede ensayar hasta que existan el PPT, el guion y el video de respaldo.
        Es el único entregable que está tan abajo.
      </p>
    </div>
  </section>
""")

    # invierto el grafo para la línea de tiempo
    inv = {i: [] for i in porid}
    for i, d in porid.items():
        for dep in d.get("dependeDe", []):
            inv[dep].append(i)


    out.append("""
</div>""")

    out.append(pie("inventario de 44 entregables"))
    open("index.html", "w", encoding="utf-8").write("".join(out))


if __name__ == "__main__":
    build_index()
    print("Generado: index.html")
