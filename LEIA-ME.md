# Pendente: punhais (Hip / Weapon)

Os feitiços `Spell_Dagger_Hip` (0x840) e `Spell_Dagger_Weapon` (0x841) mostram o punhal à anca ou na mão e precisam de
`@APPLYSPELL` / `@UNAPPLYSPELL`. Esse caminho do Rhea crasha ao equipar o arco, por isso as linhas `$Dagger_*` do `.ini`
estão comentadas.

A pasta OAR `Dagger unequip idle` fica aqui, fora do pacote: a condição dela é `HasSpell 0x840` negada. Sem o feitiço
nunca aplicado, essa pasta passaria a ser escolhida sempre que o arco está na mão (com o punhal vestido) e substituiria o idle normal.

Os combos com o arco na mão não dependem destes dois feitiços: usam os marcadores `@CAST` (Combo_W, Combo_S, ...) e o
Keytrace. Falta apenas o visual dos punhais.

Para voltar a incluir: mover a pasta para `BowRapidCombo/Data/` (mesma estrutura de caminhos), descomentar as linhas `$Dagger_*`
no `.ini` e só depois de o Rhea ter o `@APPLYSPELL`/`@UNAPPLYSPELL` corrigido (ou de haver outra solução sem scripts).
