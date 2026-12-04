# Cria dist/SupremeArcher_vX.zip pronto para instalar no MO2 (conteudo da pasta Data).
import os, zipfile
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v = open(os.path.join(root, "VERSION")).read().strip()
os.makedirs(os.path.join(root, "dist"), exist_ok=True)
out = os.path.join(root, "dist", "SupremeArcher_v%s.zip" % v)
data = os.path.join(root, "Data")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for pasta, _, fich in os.walk(data):
        for f in fich:
            p = os.path.join(pasta, f); z.write(p, os.path.relpath(p, data).replace(os.sep, "/"))
print("Criado:", out, len(zipfile.ZipFile(out).namelist()), "ficheiros")
