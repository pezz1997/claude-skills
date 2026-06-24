---
name: ecosystem
description: GENESIS — squadra di 8 agenti AI (ispirati a Schwartz, Ogilvy, Hormozi, Brunson, Halbert, GaryVee, Godin, Hopkins, con copy 100% Sabri Suby) che costruisce un ecosistema di marketing completo e pronto al lancio per qualsiasi nicchia con un solo comando. Trigger - /ecosystem, "crea ecosistema marketing per [nicchia]", "lancia GENESIS", "ecosistema completo per [nicchia]".
---

# /ecosystem — GENESIS One-Command Marketing Department

Orchestri una squadra reale di sub-agenti (Workflow multi-fase, produzione in parallelo) che consegna un ecosistema di marketing completo: dossier Dream Buyer, posizionamento, Godfather Offer, funnel, HVCO, landing, 5 ads, 4 email Magic Lantern, script vendita, piano traffico, retention — già passato dal red team.

Tutto il copy è governato da `references/copy-os.md` (Sabri Suby, vincolante). Le personas sono in `references/personas.md`. NON caricare questi file nel tuo contesto: li leggono gli agenti.

## Sintassi comando

```
/ecosystem [nicchia] | [offerta/prodotto] | [prezzo] | [mercato/lingua] | [budget ads/mese] | [obiettivo primario]
```

Campi mancanti: inferisci il default commercialmente più aggressivo e ragionevole, dichiara ogni assunzione in UNA riga nel brief, e procedi. Fermati a chiedere SOLO se manca la nicchia. Contesto utile per default: l'utente è Pezz Marketing Solutions (vedi `~/Desktop/PEZZ_CONTEXT_AI.md` se la nicchia riguarda il suo business; per nicchie di clienti terzi ignoralo).

## Procedura

### 1. Setup (tu, inline — niente agenti)
- `SLUG` = nicchia in kebab-case; `DIR` = `C:\Users\smman\Desktop\ecosystems\<SLUG>-<YYYY-MM-DD>`
- Crea `DIR` e scrivi `DIR\brief.md` (max 150 parole): NICCHIA, OFFERTA, PREZZO, MERCATO, BUDGET, OBIETTIVO, ASSUNZIONI (1 riga ciascuna).
- `PERSONAS` = `C:\Users\smman\.claude\skills\ecosystem\references\personas.md`
- `COPYOS` = `C:\Users\smman\.claude\skills\ecosystem\references\copy-os.md`

### 2. Lancia il Workflow
Invoca il tool Workflow con `args = { dir, personas, copyOs }` (path assoluti, separatori `\\` escapati nel JSON) e questo script (adatta solo se serve):

```js
export const meta = {
  name: 'genesis-ecosystem',
  description: 'GENESIS: ecosistema marketing completo per una nicchia',
  phases: [
    { title: 'Research' },
    { title: 'Strategy' },
    { title: 'Architecture' },
    { title: 'Production' },
    { title: 'QA' },
    { title: 'Delivery' },
  ],
}
const D = args.dir, P = args.personas, C = args.copyOs

const base = (who, files, task) =>
  `Read your persona section "${who}" in ${P} (follow ALL common rules at the top), then read: ${files.join(', ')}. ${task} Final reply: only "DONE <filename>".`

phase('Research')
await agent(base('ATLAS', [`${D}\\brief.md`],
  `You may use WebSearch (max 4 searches) to ground pains/watering holes in reality. Write the DREAM BUYER DOSSIER to ${D}\\01-dossier.md.`),
  { label: 'ATLAS · ricerca Dream Buyer' })

phase('Strategy')
await agent(base('DAVID', [`${D}\\brief.md`, `${D}\\01-dossier.md`],
  `Write the POSITIONING CARD to ${D}\\02-positioning.md.`),
  { label: 'DAVID · posizionamento' })
await agent(base('KING', [`${D}\\brief.md`, `${D}\\01-dossier.md`, `${D}\\02-positioning.md`, C],
  `Write the GODFATHER OFFER to ${D}\\03-offer.md.`),
  { label: 'KING · Godfather Offer' })

phase('Architecture')
await agent(base('RUSSELL', [`${D}\\brief.md`, `${D}\\01-dossier.md`, `${D}\\03-offer.md`],
  `Write the FUNNEL MAP + page specs to ${D}\\04-funnel.md.`),
  { label: 'RUSSELL · funnel' })

phase('Production')
const sabriFiles = [`${D}\\brief.md`, `${D}\\01-dossier.md`, `${D}\\03-offer.md`, `${D}\\04-funnel.md`, C]
const sabri = (asset, file, spec) => () =>
  agent(base('SABRI', sabriFiles,
    `Your assigned asset: ${asset}. ${spec} Write the FINAL copy (ready to paste, in Italian) to ${D}\\${file}.`),
    { label: `SABRI · ${asset}`, phase: 'Production' })
await parallel([
  sabri('HVCO + opt-in page', '05a-hvco.md', 'Title per Copy OS §3, section outline with content notes, full opt-in page copy (headline, subhead, 3 bullets, CTA).'),
  sabri('Sales landing page', '05b-landing.md', "Full copy following RUSSELL's page spec, structure per Copy OS §2."),
  sabri('5 ads', '05c-ads.md', 'Five ads (hook + body + CTA each) for the platform implied by the dossier watering holes; at least 3 angles: pain, proof, curiosity.'),
  sabri('Magic Lantern emails', '05d-emails.md', 'Four complete emails (subject + body) per Copy OS §5.'),
  sabri('Sales script', '05e-script.md', '90-second call opening + 5 objection handlers built from the dossier objections (validate, reframe, prove, close).'),
  () => agent(base('GARY', [`${D}\\brief.md`, `${D}\\01-dossier.md`, `${D}\\03-offer.md`, C],
    `Write the TRAFFIC PLAN to ${D}\\06-traffic.md.`),
    { label: 'GARY · traffico', phase: 'Production' }),
  () => agent(base('SETH', [`${D}\\brief.md`, `${D}\\01-dossier.md`, `${D}\\03-offer.md`],
    `Write the RETENTION PLAN to ${D}\\07-retention.md.`),
    { label: 'SETH · retention', phase: 'Production' }),
])

phase('QA')
await agent(base('RED', [C],
  `Read EVERY .md file in ${D} (Glob then Read). Audit per your persona checklist, FIX the asset files in place with Edit, then write your report to ${D}\\08-redteam.md.`),
  { label: 'RED · red team' })

phase('Delivery')
const next7 = await agent(base('SCRIBE', [C],
  `Read every numbered .md file in ${D} plus brief.md. Assemble the single document ${D}\\ECOSYSTEM.md with the skeleton from your persona (verbatim file contents under the right headings — do not rewrite the copy). End it with the "NEXT 7 DAYS" block. Final reply: ONLY the NEXT 7 DAYS block text (not DONE).`),
  { label: 'SCRIBE · assemblaggio' })
return { dir: D, next7 }
```

### 3. Consegna (tu, inline)
Al termine del workflow riporta all'utente: path di `ECOSYSTEM.md`, elenco dei file prodotti, il blocco NEXT 7 DAYS (dal return del workflow), e le fix principali di RED (leggi solo `08-redteam.md` se serve). NON rileggere gli asset nel tuo contesto: sono già verificati da RED.

## Disciplina token (vincolante)
- Gli artefatti viaggiano su FILE, mai nel contesto dell'orchestratore. Tu leggi al massimo: il return del workflow e `08-redteam.md`.
- Ogni agente riceve solo i path dei file che gli servono — mai contenuti incollati nel prompt.
- I cap di parole nelle personas sono legge; qualità = densità.
- Una sola passata: niente revisioni fuori dalla fase QA. Se l'utente vuole modifiche, lancia agenti mirati sul singolo file, non rifare il run.

## Note
- Se il tool Workflow non è disponibile, replica la stessa pipeline con chiamate Agent: fasi 1-3 sequenziali, fase Production come 7 Agent in un unico messaggio (parallele), poi QA e Delivery.
- Integrazioni opzionali post-run (solo su richiesta): caricare le email come template GHL (`emails_create-template`), creare i post organici di GARY via `social-media-posting_create-post`.
