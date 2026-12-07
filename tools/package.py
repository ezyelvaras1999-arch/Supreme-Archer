# Cria dist/<Mod>_vX.zip pronto para instalar no MO2 (conteudo da pasta Data do mod).
# Uso: python tools/package.py [SupremeArcher|BowRapidCombo]
import os, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mods import ROOT, escolher

nome, data, versao, _ = escolher(sys.argv)
v = open(versao).read().strip()
os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
out = os.path.join(ROOT, "dist", "%s_v%s.zip" % (nome, v))
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for pasta, _, fich in os.walk(data):
        for f in fich:
            p = os.path.join(pasta, f); z.write(p, os.path.relpath(p, data).replace(os.sep, "/"))
print("Criado:", out, len(zipfile.ZipFile(out).namelist()), "ficheiros")
