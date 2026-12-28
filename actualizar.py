"""Descarga el pronóstico por municipio del SMN y guarda solo Nuevo León en conagua.json."""
import gzip, json, datetime, urllib.request

URL = "https://smn.conagua.gob.mx/tools/GUI/webservices/?method=1"
crudo = urllib.request.urlopen(URL, timeout=120).read()
if crudo[:2] == b"\x1f\x8b":
    crudo = gzip.decompress(crudo)
campos = ("nmun", "dloc", "desciel", "tmin", "tmax", "probprec")
filas = [{c: x.get(c) for c in campos} for x in json.loads(crudo) if str(x.get("ides")) == "19"]
if not filas:
    raise SystemExit("Sin datos de Nuevo León; se conserva el archivo anterior")
filas.sort(key=lambda x: (x["nmun"] or "", x["dloc"] or ""))
ahora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6)))
with open("conagua.json", "w", encoding="utf-8") as f:
    json.dump({"descargado": ahora.strftime("%d/%m/%Y %H:%M"), "filas": filas}, f, ensure_ascii=False)
print(len(filas), "registros")
