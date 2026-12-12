# Bow Rapid Combo v3 - backport para Skyrim LE

Backport do mod de animações **Bow Rapid Combo v3** (Skyrim SE) para o Skyrim LE (32 bits).
Vive no mesmo repositório do Supreme Archer e gera o seu próprio zip (`BowRapidCombo_vX.zip`).
**Ainda não testado no jogo.**

## Conteúdo do pacote (v0.2.1)
- `BowRapidCombo.esp`, que tem o **HotKeySkill.esp** como master (as propriedades `HKSIdleA` a `F` do script de combos apontam para os idles `CustomIdleA` a `F` dele).
- O OAR do **Dynamic Bow Animation** (`Dynamic Bow Animation`), que dá as animações base do arco; a sua pasta `Belt Quiver` está em `Pendente_IED/`.
- O **HotKeySkill** já não vem neste zip: é outro mod deste repositório (`HotKeySkill/`, workflow "Empacotar HotKeySkill") e tem de ser instalado também.

## Requisitos (LE)
- **HotKeySkill** (neste repositório, pasta `HotKeySkill/`), com o Nemesis executado para o mod `hotkey`
- SKSE
- Themis (lê as pastas OAR / `config.json`)
- PayloadInterpreter LE
- Leitor do `Keytrace.esp`
- TrueDirectionalMovement LE (COEUS), usado pela esquiva (TK Dodge); a variável `807` do `TrueDirectionalMovement.esp` tem de existir

## Usar em alternativa ao Supreme Archer
Os dois mods mexem nas animações de arco. Por agora usa-se um **ou** o outro.

## O que foi feito em relação à conversão LE inicial
- Os 11 `.pex` passaram do cabeçalho SE (3.2) para o do LE (3.1).
- Condições OAR: nenhuma foi convertida para DAR (o Themis lê OAR).
- `IED_GearNodePlacementHint` (do Immersive Equipment Displays, que ainda não existe em LE) foi retirada das pastas `Rapid Shot 2` e `Rapid Shot 3`.
- As 6 pastas **Belt Quiver** do Bow Rapid Combo e a do Dynamic Bow Animation (aljava no cinto) saíram do pacote e estão em `Pendente_IED/` até o IED LE estar pronto.
- Adicionado o `.ini` do PayloadInterpreter (`SKSE/PayloadInterpreter/Config/Bow Rapid Combo.ini`), igual ao do SE; os FormIDs do ESP mantêm-se.
- A opção **Remove skill level** já vem aplicada (a pasta `Professional Skill` não verifica o nível). A esquiva **Archer Dodge** está incluída.

## v0.1.1: sem `@APPLYSPELL` / `@UNAPPLYSPELL`
O Rhea crasha (CTD ao equipar o arco) ao executar `@UNAPPLYSPELL` no jogador, por isso este mod não os usa.
- Os feitiços `Spell_Timing_Start` (0x83A), `Spell_Effect` (0x83B) e `Spell_Effect2` (0x83C) deixaram de ser habilidades permanentes e passaram a feitiços de uso único com duração própria (ESP), lançados por `@CAST` no `.ini`.
- Durações: 1 s, 3 s e 3 s (a duração de um efeito é sempre em segundos inteiros; editável no xEdit, em Effects, no campo Duration de cada um dos 3 feitiços).
- Diferenças em relação ao SE: a janela do Perfect Shot é de 1 s (era 0,3 s) e os marcadores podem ficar ligados até ao fim da duração depois de soltar o arco.
- Os punhais (Hip/Weapon, 0x840/0x841) ficam sem o visual: as linhas `$Dagger_*` estão comentadas e a pasta OAR `Dagger unequip idle` está em `Pendente_Punhais/`. Os combos com o arco na mão não dependem deles.
- `tools/check_data.py BowRapidCombo` falha se o `.ini` voltar a ter `@APPLYSPELL` ou `@UNAPPLYSPELL`.

## Não incluído
- **DKAF** (`IdleStop.json`): só existe para SE.
- **InventoryInjector**: só dá um ícone de adaga no inventário.
- **Spaghetti Western Compatibility Patch**: ESP alternativo (muda 2 registos IDLE); o ESP incluído é o principal.

## Estrutura
- `Data/` - conteúdo que vai para o zip (instalar no MO2).
- `Pendente_IED/Data/` - pastas OAR guardadas para quando houver IED LE (não entram no zip).
- `Pendente_Punhais/Data/` - pasta OAR dos punhais, guardada até haver solução para o `@APPLYSPELL` (não entra no zip).
- `VERSION` - versão do zip.

O formato LE é verificado pelo GitHub Actions: `python tools/check_data.py BowRapidCombo`
(hkx 32 bits, nif LE, dds sem DX10, pex LE, json válido, sem condições IED, sem `@APPLYSPELL`/`@UNAPPLYSPELL` e com o `BowRapidCombo.esp` presente).
