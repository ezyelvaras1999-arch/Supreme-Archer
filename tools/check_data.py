# Verifica que a pasta Data so tem ficheiros no formato do Skyrim LE (32 bits).
# Corre automaticamente no GitHub Actions antes de empacotar.
# Uso: python tools/check_data.py [SupremeArcher|BowRapidCombo]
import json, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mods import MODS, escolher

nome, root, _, sem_ied = escolher(sys.argv)
erros = []
sem_apply = MODS[nome]["sem_applyspell"]
n = {"hkx": 0, "nif": 0, "dds": 0, "pex": 0, "json": 0, "ini": 0}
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
        elif low.endswith(".json"):
            n["json"] += 1
            txt = open(p, "rb").read().decode("utf-8-sig")
            try: json.loads(txt)
            except ValueError as e: erros.append("json invalido (%s): %s" % (e, rel))
            if sem_apply and '"HasSpell"' in txt:
                erros.append("condicao HasSpell depende de feiticos ligados por @APPLYSPELL (mover a pasta para Pendente_Punhais): " + rel)
            if sem_ied and "IED_GearNodePlacementHint" in txt:
                erros.append("condicao IED (nao existe no LE; mover para Pendente_IED): " + rel)
        elif low.endswith(".ini") and sem_apply:
            n["ini"] += 1
            for i, lin in enumerate(open(p, "rb").read().decode("latin-1").splitlines(), 1):
                l = lin.strip().upper()
                if l.startswith("$") and ("@APPLYSPELL" in l or "@UNAPPLYSPELL" in l):
                    erros.append("%s:%d usa @APPLYSPELL/@UNAPPLYSPELL (crasha no Rhea; usar @CAST com duracao)" % (rel, i))
for e in MODS[nome]["obrigatorios"]:
    if not os.path.isfile(os.path.join(root, e)): erros.append("falta o ficheiro obrigatorio " + e + " (se vem de um zip, correr tools/extrair.py)")
print("Mod:", nome, "- verificados:", n)
if erros:
    print("\n".join(" ERRO " + e for e in erros)); sys.exit(1)
print("OK - tudo no formato LE")
