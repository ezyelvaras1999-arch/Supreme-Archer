# Supreme Archer (LE) — v0.1.0

Backport para **Skyrim LE 1.9.32** de três mods de arco do SE, num único mod e num único plugin:

| Origem (Nexus) | O que traz |
|---|---|
| BashToMcoPA (114590) | Idles de bash/zoom do arco ligados ao MCO |
| MHW_bow (114608) | Arco estilo Monster Hunter World: disparos, flechas especiais, animações |
| Bow_Charge_Plus (59124) | Disparo carregado, esquivas com arco, MCM |

Plugin final: **SupremeArcher.esp** (substitui `BashToMcoPA.esp`, `MHWbow.esp` e `Bow Charge Plus.esp` — desativa/remove os três originais).

## Requisitos (LE)
SKSE 1.7.3, SkyUI (MCM), DAR + Themis (ou o teu runtime DAR), **Keytrace.esp**, **PayloadInterpreter (LE)**, MCO, TK Dodge (TUDM).

## O que já está convertido (pasta `Data`)
- ESP único, formato LE (versão de registo 43), 1 master (Skyrim.esm), 121 registos, sem IDs repetidos.
- Scripts `.pex`: cabeçalho ajustado de Papyrus 3.2 (SE) para 3.1 (LE). Não há `.psc`, por isso não foram recompilados.
- Condições DAR com o nome novo do plugin e IDs novos.
- `SKSE/PayloadInterpreter/Config/SupremeArcher.ini` (era `MHWbow.ini`).
- Texturas BC7 → DXT5 (o LE não lê BC7). Sons `.wav` iguais.

## O que falta: converter (pasta `PARA_CONVERTER`)
A pasta tem a **mesma estrutura** de `Data`, com os originais SE:
- **94 animações `.hkx`** (64 → 32 bits). Já fazes isto com as outras.
- **18 meshes `.nif`** (efeitos, flechas, explosões; stream 100 SE → 83 LE). Sem esta conversão os efeitos ficam invisíveis ou podem dar CTD. Experimenta Cathedral Assets Optimizer (modo Skyrim LE) ou Outfit Studio/NifSkope.

Passos: converte cada ficheiro **no mesmo sítio**, depois copia o conteúdo de `PARA_CONVERTER` para dentro de `Data` (juntar pastas). `tools/check_data.py` (e o GitHub Actions) recusa o pacote se sobrar algum hkx 64 bits, nif SE ou textura BC7 dentro de `Data`.

## Instalar
Zip gerado pelo GitHub Actions (aba Actions → artifact `SupremeArcher`) → instalar no MO2. Ou zipar a pasta `Data` à mão.

## Tabela de FormIDs (para referência)
| Origem | FormIDs originais | Novos (no SupremeArcher.esp) |
|---|---|---|
| MHW_bow | 800–83A | **iguais** (800–83A) — por isso o `.ini` não mudou de IDs |
| Bow Charge Plus | 800–83E | **+0x100** (900–93E) |
| BashToMcoPA | 801, 802 | A01, A02 |

Condições DAR e globais do Bow Charge Plus: `0x827 → 0x927`, `0x828 → 0x928`.

## Riscos conhecidos (não testados no jogo)
1. Registos `PROJ/EXPL/ARMO/ARMA/PERK/IMAD` foram só re-etiquetados para versão 43; os tamanhos batem com o formato LE, mas só o jogo confirma.
2. `.pex` com cabeçalho alterado (3.2 → 3.1): se o Papyrus recusar, vê `Papyrus.0.log`; a solução seria recompilar com os `.psc`.
3. Caminho do `.ini` do PayloadInterpreter: confirma que é onde a versão LE o lê (compara com outro mod teu que o use).
4. Mods externos que testem `BashToMcoPA.esp`, `MHWbow.esp` ou `Bow Charge Plus.esp` pelo nome deixam de funcionar.

## Ferramentas
- `tools/merge_esp.py` — gerou o ESP a partir dos 3 originais (só precisa de Python).
- `tools/check_data.py`, `tools/package.py`, `.github/workflows/build.yml`.
