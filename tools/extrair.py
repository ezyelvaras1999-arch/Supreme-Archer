# Extrai os zips guardados no repositorio para a pasta Data do mod (o workflow corre isto antes de verificar e empacotar).
# Uso: python tools/extrair.py [HotKeySkill]
import os, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mods import MODS, ROOT, escolher

nome, data, _, _ = escolher(sys.argv)
zips = MODS[nome]["zips"]
if not zips:
    print("Mod %s nao tem zips para extrair." % nome); sys.exit(0)
alvo = os.path.realpath(data)
for z in zips:
    caminho = os.path.join(ROOT, z)
    if not os.path.isfile(caminho): sys.exit("Falta o zip: " + z)
    with zipfile.ZipFile(caminho) as zf:
        for info in zf.infolist():
            destino = os.path.realpath(os.path.join(alvo, info.filename))
            if destino != alvo and not destino.startswith(alvo + os.sep):
                sys.exit("Caminho invalido no zip: " + info.filename)
        zf.extractall(alvo)
        print("Extraido %s -> %s (%d ficheiros)" % (z, os.path.relpath(alvo, ROOT), len(zf.infolist())))
