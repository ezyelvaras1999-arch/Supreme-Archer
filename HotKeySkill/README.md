# HotKeySkill - port para Skyrim LE

Port do HotKeySkill (Skyrim SE) para o Skyrim LE (32 bits). É dependência do **Bow Rapid Combo** (o `BowRapidCombo.esp` tem-no como master:
dá os idles `CustomIdleA` a `F` e os eventos/clips `HKS_*` usados pelos ataques direcionais e pelos combos).
**Ainda não testado no jogo.**

## Requisitos (LE)
- SKSE
- SkyUI (menu MCM do `HKSConfigScript`)
- Nemesis (o mod `Nemesis_Engine/mod/hotkey` tem de ser executado para criar os clips `HKS_*`)

## Estrutura deste repositório
- `Data/` - ficheiros pequenos e editáveis, guardados soltos: `HotKeySkill.esp`, `Seq/HotKeySkill.seq`, `Scripts/*.pex` e `Scripts/source/*.psc`.
- `HotKeySkill_base.zip` - a maior parte do mod (582 ficheiros do Nemesis `hotkey`, `Interface/`, `Animation Events List.txt`, `source example for modder/`).
  O workflow extrai-o para `Data/` antes de verificar e empacotar (`python tools/extrair.py HotKeySkill`). O que for extraído localmente não é para commitar (está no `.gitignore`).
- `VERSION` - versão do zip.

## O que foi alterado em relação ao port original
- Os 4 `.pex` do HotKeySkill (`HKSMechScript`, `HKSConfigScript`, `OnOffSwitchScript`, `VariableSwitchScript`) passaram do cabeçalho SE (3.2) para o do LE (3.1). Nada mais foi alterado.
- O `QuestSpellAdd` (`.pex` e `.psc`) também vem no Bow Rapid Combo: é o mesmo ficheiro, por isso não há conflito.

## Atualizar o zip base
Alterar os ficheiros dentro de `HotKeySkill_base.zip` e voltar a guardar o zip no repositório (mantém os caminhos relativos a `Data/`).

## Gerar o pacote
Actions > "Empacotar HotKeySkill" > Run workflow (só corre manualmente).
