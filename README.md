# claude-skills

Collezione di skill per **Claude Code** — automazioni per marketing direct response, funnel, generazione contenuti e tooling.

> Mantenute da Andrea Pezzuto ([Pezz Marketing Solutions](mailto:smm.andrea.pezzuto@gmail.com)).

## Installazione

Clona dentro la cartella skill di Claude Code:

```bash
git clone https://github.com/<utente>/claude-skills.git
# poi copia/symlinka le cartelle che ti servono in ~/.claude/skills/
```

Ogni cartella è una skill autonoma con il suo `SKILL.md` (frontmatter `name` + `description` con i trigger).

## Skill incluse

### Marketing & funnel (metodo Theory)
| Skill | Cosa fa |
|---|---|
| `theory-playbook` | Playbook strategico: posizionamento, value ladder, le 6 leve del metodo Theory |
| `theory-funnel-architect` | Architettura funnel: value ladder Free→Call→Premium + skeleton 12 blocchi |
| `theory-landing-builder` | Copy completo di landing page, blocco per blocco, direct response IT |
| `theory-proof-system` | Sistema di prove (proof recycling) + garanzie estreme |
| `funnel-master` | Funnel completi (architettura + copy IT) con framework dei top converter |
| `ecosystem` | GENESIS: ecosistema marketing completo per una nicchia con un comando |

### Contenuti & media
| Skill | Cosa fa |
|---|---|
| `video-transcribe` | Trascrizione locale video/audio con Whisper (offline) → txt/srt/vtt/json |
| `pdf-to-md` | Conversione PDF → Markdown ad alta fedeltà (Docling/IBM): tabelle, immagini, formule |
| `graphify` | Qualsiasi input → knowledge graph con community detection + query |

### UI / Dev
| Skill | Cosa fa |
|---|---|
| `ui-ux-pro-max` | Bundle design: banner, brand, design-system, slides, ui-styling |
| `composition-patterns` | Pattern di composizione React scalabili |
| `react-best-practices` | Linee guida performance React/Next.js (Vercel) |
| `react-native-skills` | Best practice React Native / Expo |
| `web-design-guidelines` | Review UI/accessibilità contro le Web Interface Guidelines |

## Nota sulle skill `theory-*`

Le quattro skill `theory-*` sono **ricostruzioni metodologiche** ottenute dal reverse-engineering pubblico dell'ecosistema Theory Holding / Alex Theory: estraggono e formalizzano il *metodo* (pattern di posizionamento, funnel, prova, garanzia) per riapplicarlo eticamente ad altre nicchie. **Non contengono né riproducono materiali proprietari di terzi.** Regola di fondo: ogni prova e ogni garanzia generate devono essere reali e sostenibili.

## Licenza

Vedi [LICENSE](LICENSE). Le skill di terze parti incluse (React/Vercel, Anthropic, ecc.) restano soggette alle rispettive licenze originali.
