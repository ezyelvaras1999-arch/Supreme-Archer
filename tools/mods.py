# Lista dos mods deste repositorio. Cada mod tem a sua pasta Data e o seu ficheiro VERSION.
# Uso: python tools/extrair.py [mod]   (so para mods com zips)
#      python tools/check_data.py [mod]   /   python tools/package.py [mod]
# "zips": zips guardados no repositorio que o workflow extrai para a pasta Data antes de verificar e empacotar.
# "obrigatorios": ficheiros que tem de existir em Data (plugins, ficheiros do zip).
# Sem argumento usa SupremeArcher (comportamento antigo).
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODS = {
    "SupremeArcher": {"data": "Data", "version": "VERSION", "sem_ied": False, "sem_applyspell": False, "obrigatorios": [], "zips": []},
    "BowRapidCombo": {"data": "BowRapidCombo/Data", "version": "BowRapidCombo/VERSION", "sem_ied": True, "sem_applyspell": True, "obrigatorios": ["BowRapidCombo.esp"], "zips": []},
    "HotKeySkill": {"data": "HotKeySkill/Data", "version": "HotKeySkill/VERSION", "sem_ied": False, "sem_applyspell": False,
                    "obrigatorios": ["HotKeySkill.esp", "Nemesis_Engine/mod/hotkey/info.ini"],
                    "zips": ["HotKeySkill/HotKeySkill_base.zip"]},
}

def escolher(argv):
    nome = argv[1] if len(argv) > 1 else "SupremeArcher"
    if nome not in MODS:
        sys.exit("Mod desconhecido: %s (disponiveis: %s)" % (nome, ", ".join(MODS)))
    m = MODS[nome]
    return nome, os.path.join(ROOT, m["data"]), os.path.join(ROOT, m["version"]), m["sem_ied"]
