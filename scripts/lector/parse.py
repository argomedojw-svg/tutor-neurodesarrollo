"""Convierte el capítulo DSM (markdown OCR) en bloques estructurados (JSON)."""
import re, sys, json, html

SRC = sys.argv[1]
OUT = sys.argv[2]
lines = open(SRC, encoding="utf-8").read().split("\n")

# ---- jerarquía explícita (número de línea 1-based -> nivel) ----
PART = {7, 33, 183, 433, 643, 867, 1051, 1362}          # nivel 1: bloques del capítulo
DIS = {35, 171, 177, 189, 259, 311, 389, 423, 435, 647, 853, 861, 869,
       1053, 1133, 1210, 1348, 1354, 1368, 1380}           # nivel 2: trastornos
SUB = {705, 713, 897, 1218, 1230, 1250}                    # nivel 4
SUB5 = {899, 909, 917}                                     # nivel 5
CODE_HEAD = {857}                                          # "## F90.8" es un código, no un título
SKIP = {3}                                                 # título del capítulo (va en la cabecera)
MOVE_BEFORE = {1059: 1057}                                 # el código F82 interrumpía el Criterio A
FORCE_JOIN = {1346}                                        # párrafo cortado que empieza con mayúscula

# ---- correcciones de OCR (palabra completa) ----
FIX = {
 "deficits": "déficits", "deficit": "déficit", "sintomas": "síntomas", "sintoma": "síntoma",
 "silabas": "sílabas", "vacias": "vacías", "ritmico": "rítmico", "cocaina": "cocaína",
 "categoria": "categoría", "estimulos": "estímulos", "estimulo": "estímulo", "tardio": "tardío",
 "varian": "varían", "varián": "varían", "monotonia": "monotonía", "minoria": "minoría",
 "dificil": "difícil", "dificiles": "difíciles", "disfuncion": "disfunción", "enfasis": "énfasis",
 "específicadas": "especificadas", "específicadores": "especificadores", "especificas": "específicas",
 "fisicos": "físicos", "reciprocas": "recíprocas", "rigidos": "rígidos", "sindrome": "síndrome",
 "Sindrome": "Síndrome", "sindromes": "síndromes", "sustitucion": "sustitución",
 "tipicamente": "típicamente", "aversion": "aversión", "existian": "existían", "cumplian": "cumplían",
 "pragnática": "pragmática", "aparencia": "apariencia", "intellectual": "intelectual",
 "invalidas": "inválidas", "explicitas": "explícitas", "explicitamente": "explícitamente",
 "asi": "así", "asociía": "asocia", "limite": "límite", "contics": "con tics", "autism": "autismo",
}
fixlog = {}
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")

def fix_words(s):
    def rep(m):
        w = m.group(0)
        if w in FIX:
            fixlog[(w, FIX[w])] = fixlog.get((w, FIX[w]), 0) + 1
            return FIX[w]
        return w
    s = WORD.sub(rep, s)
    # espacios que el OCR perdió
    n0 = s
    s = re.sub(r"p\.ej\.", "p. ej.", s)
    s = re.sub(r"(?<=[a-záéíóúñ])\(", " (", s)
    s = re.sub(r"(?<=[a-záéíóúñ])\[", " [", s)
    s = re.sub(r"(?<=[a-záéíóúñ\]]),(?=[a-záéíóúñ])", ", ", s)
    s = re.sub(r"(?<=[a-záéíóúñ]):(?=[A-Za-záéíóúñ])", ": ", s)
    s = re.sub(r"(?<=\d)“", " “", s)
    s = re.sub(r",véase", ", véase", s)
    s = s.replace("atención/ hiperactividad", "atención/hiperactividad")
    if "pocas comprensión" in s:
        s = s.replace("pocas comprensión", "poca comprensión")
        fixlog[("pocas comprensión", "poca comprensión")] = fixlog.get(("pocas comprensión", "poca comprensión"), 0) + 1
    if s != n0:
        fixlog[("espaciado", "")] = fixlog.get(("espaciado", ""), 0) + 1
    return s

def clean_head(t):
    return re.sub(r"\s+", " ", t.replace("/ h", "/h") if False else t).strip()

blocks = []   # dicts: t=type
def last_para():
    for b in reversed(blocks):
        if b["t"] == "p":
            return b
        if b["t"] in ("h",):
            return None
    return None

def add_para(text, ln):
    starts_cont = (re.match(r"^[a-záéíóúñ\[]", text) and not re.match(r"^[a-i]\. ", text)) or ln in FORCE_JOIN
    if starts_cont:
        p = last_para()
        if p is not None:
            if p["x"].endswith("-"):
                p["x"] = p["x"][:-1] + text
                fixlog[("unión de palabra cortada por guion", "")] = fixlog.get(("unión de palabra cortada por guion", ""), 0) + 1
            else:
                p["x"] = p["x"] + " " + text
                fixlog[("unión de párrafo cortado por salto de página", "")] = fixlog.get(("unión de párrafo cortado por salto de página", ""), 0) + 1
            p["lines"].append(ln)
            return
    blocks.append({"t": "p", "x": text, "lines": [ln]})

def parse_table(raw):
    rows = re.findall(r"<tr>(.*?)</tr>", raw, flags=re.S)
    return [[c for c in re.findall(r"<td>(.*?)</td>", r, flags=re.S)] for r in rows]

pending_caption = None
moved = {}
i = 0
n = len(lines)
while i < n:
    ln = i + 1
    raw = lines[i]
    s = raw.strip()
    i += 1
    if not s or ln in SKIP:
        continue
    if s.startswith("<div") and "<img" in s:
        blocks.append({"t": "img", "lines": [ln]})
        continue
    if re.match(r"^</?div", s):
        continue
    if s.startswith("<table"):
        # una tabla puede ocupar varias líneas (celdas con saltos)
        buf = raw
        while "</table>" not in buf:
            buf += "\n" + lines[i]; i += 1
        rows = parse_table(buf)
        if rows and rows[0][0].strip() == "Criterios diagnósticos":
            # criterios maquetados como tabla por el OCR -> texto normal
            blocks.append({"t": "h", "lv": 3, "x": "Criterios diagnósticos", "lines": [ln]})
            blocks.append({"t": "code", "x": rows[0][1].strip(), "lines": [ln]})
            for r in rows[1:]:
                for part in r[0].split("\n"):
                    if part.strip():
                        blocks.append({"t": "p", "x": fix_words(part.strip()), "lines": [ln]})
            continue
        rows = [[fix_words(re.sub(r"\s+", " ", c).strip()) for c in r] for r in rows]
        if pending_caption and pending_caption.endswith("(cont.)"):
            # continuación de la Tabla 1: se une a la tabla anterior y se omite la cabecera repetida
            prev = next(b for b in reversed(blocks) if b["t"] == "table")
            assert rows[0] == prev["rows"][0], "cabecera distinta"
            prev["rows"].extend(rows[1:])
            prev["dropped"].append({"caption": pending_caption, "header": rows[0]})
        else:
            blocks.append({"t": "table", "cap": pending_caption, "rows": rows, "dropped": [], "lines": [ln]})
        pending_caption = None
        continue
    if s.startswith("TABLA "):
        pending_caption = s
        continue
    if ln in CODE_HEAD:
        blocks.append({"t": "code", "x": s.lstrip("# ").strip(), "lines": [ln]})
        continue
    m = re.match(r"^(#+)\s*(.*)$", s)
    if m or ln in DIS:
        text = m.group(2).strip() if m else s
        lv = 1 if ln in PART else 2 if ln in DIS else 4 if ln in SUB else 5 if ln in SUB5 else 3
        blocks.append({"t": "h", "lv": lv, "x": fix_words(text), "lines": [ln]})
        continue
    if re.fullmatch(r"F\d\d(\.\d+)?", s):
        b = {"t": "code", "x": s, "lines": [ln]}
        if ln in MOVE_BEFORE:
            tgt = MOVE_BEFORE[ln]
            k = next(j for j, bb in enumerate(blocks) if tgt in bb["lines"])
            blocks.insert(k, b)
            fixlog[("código F82 colocado antes del Criterio A (interrumpía la frase)", "")] = 1
        else:
            blocks.append(b)
        continue
    add_para(fix_words(s), ln)

blocks.insert(0, {"t": "h", "lv": 0, "x": lines[2].lstrip("# ").strip(), "lines": [3]})
json.dump({"blocks": blocks, "fixes": [[a, b, c] for (a, b), c in sorted(fixlog.items(), key=lambda x: -x[1])]},
          open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(blocks), "bloques")
for (a, b), c in sorted(fixlog.items(), key=lambda x: -x[1]):
    print(c, a, "->", b)
