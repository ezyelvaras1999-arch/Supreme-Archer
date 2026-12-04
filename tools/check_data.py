# Verifica que a pasta Data so tem ficheiros no formato do Skyrim LE (32 bits).
# Corre automaticamente no GitHub Actions antes de empacotar.
import os, struct, sys
root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Data")
erros = []
n = {"hkx": 0, "nif": 0, "dds": 0, "pex": 0}
for pasta, _, fich in os.walk(root):
    for f in fich:
        p = os.path.join(pasta, f); low = f.lower(); rel = os.path.relpath(p, root)
        d = open(p, "rb").read(300)
        if low.endswith(".hkx"):
            n["hkx"] += 1
            if d[0x10] != 4: erros.append("hkx ainda em 64 bits (SE): " + rel)
        elif low.endswith(".nif"):
            n["nif"] += 1
            i = d.find(b"\n"); stream = struct.unpack("<I", d[i+14:i+18])[0]
            if stream != 83: erros.append("nif nao e do Skyrim LE (stream %d, devia ser 83): %s" % (stream, rel))
        elif low.endswith(".dds"):
            n["dds"] += 1
            if d[84:88] == b"DX10": erros.append("dds em formato DX10/BC7 (o LE nao le): " + rel)
        elif low.endswith(".pex"):
            n["pex"] += 1
            if d[:4] != bytes.fromhex("fa57c0de") or d[5] != 1: erros.append("pex nao e versao LE: " + rel)
print("Verificados:", n)
if erros:
    print("\n".join(" ERRO " + e for e in erros)); sys.exit(1)
print("OK - tudo no formato LE")
