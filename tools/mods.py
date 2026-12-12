# Lista dos mods deste repositorio. Cada mod tem a sua pasta Data e o seu ficheiro VERSION.
# Uso: python tools/check_data.py [mod]   /   python tools/package.py [mod]
# Sem argumento usa SupremeArcher (comportamento antigo).
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODS = {
    "SupremeArcher": {"data": "Data", "version": "VERSION", "sem_ied": False, "sem_applyspell": False, "esps": []},
    "BowRapidCombo": {"data": "BowRapidCombo/Data", "version": "BowRapidCombo/VERSION", "sem_ied": True, "sem_applyspell": True, "esps": ["BowRapidCombo.esp", "HotKeySkill.esp"]},
}

def escolher(argv):
    nome = argv[1] if len(argv) > 1 else "SupremeArcher"
    if nome not in MODS:
        sys.exit("Mod desconhecido: %s (disponiveis: %s)" % (nome, ", ".join(MODS)))
    m = MODS[nome]
    return nome, os.path.join(ROOT, m["data"]), os.path.join(ROOT, m["version"]), m["sem_ied"]
