---
name: video-transcribe
description: Trascrive video e audio in locale con Whisper (OpenAI), gratis e offline. Produce testo e/o sottotitoli con timestamp (txt, srt, vtt, json). Gestisce file singoli o intere cartelle. Default lingua italiano, modello large-v3-turbo. Trigger - /video-transcribe, "trascrivi questo video", "trascrivi audio", "trascrizione video", "sottotitoli da video", "transcribe video", "estrai testo da video/audio".
---

# video-transcribe

Trascrizione locale di video/audio con **openai-whisper**. Tutto offline, gratis, nessun upload. Lo script gestisce il bug Unicode di Windows e scrive i file in UTF-8.

## Quando usarla
- L'utente ha un file **video o audio** locale (mp4, mov, mkv, webm, mp3, m4a, wav...) da trascrivere
- Servono **sottotitoli** con timestamp (.srt / .vtt) o testo semplice (.txt)
- Trascrizione **batch** di una cartella intera
- Conversione richiesta **in locale** (no cloud, dati sensibili)

Per video **YouTube/online**: prima scaricali (vedi sezione in fondo), poi passa il file allo script.

## Prerequisiti (già installati su questa macchina)
Python 3.11 · ffmpeg · openai-whisper · PyTorch (CPU). Nessuna GPU: gira su CPU, va bene ma i modelli grandi sono più lenti.

## Uso rapido

File singolo (default: italiano, modello large-v3-turbo, output txt+srt):
```
python C:\Users\smman\.claude\skills\video-transcribe\scripts\transcribe.py "<path-al-video>"
```

Intera cartella (batch):
```
python C:\Users\smman\.claude\skills\video-transcribe\scripts\transcribe.py "C:\path\alla\cartella"
```

Solo testo, modello più leggero/veloce:
```
python C:\Users\smman\.claude\skills\video-transcribe\scripts\transcribe.py "<file>" --model medium --formats txt
```

Tutti i formati (txt, srt, vtt, tsv, json con timestamp parola):
```
python C:\Users\smman\.claude\skills\video-transcribe\scripts\transcribe.py "<file>" --formats all
```

Rilevamento automatico lingua + traduzione in inglese:
```
python C:\Users\smman\.claude\skills\video-transcribe\scripts\transcribe.py "<file>" --language auto --task translate
```

Cartella di output specifica:
```
python C:\Users\smman\.claude\skills\video-transcribe\scripts\transcribe.py "<file>" --out "C:\path\trascrizioni"
```

## Opzioni
| Flag | Default | Descrizione |
|---|---|---|
| `--model` | `large-v3-turbo` | tiny · base · small · medium · large-v3 · large-v3-turbo |
| `--language` | `Italian` | Lingua parlata. `auto` per rilevarla. |
| `--formats` | `txt,srt` | txt · srt · vtt · tsv · json · all |
| `--out` | `<dir input>/transcriptions` | Cartella di output |
| `--task` | `transcribe` | `transcribe` o `translate` (→ inglese) |
| `--overwrite` | off | Ritrascrive anche se l'output esiste già |
| `--ext` | mp4,mov,mkv,avi,webm,m4a,mp3,wav,flac,aac,ogg | Estensioni raccolte in modalità cartella |

## Quale modello scegliere
| Modello | Qualità | Velocità (CPU) | Quando |
|---|---|---|---|
| `medium` | buona | media | trascrizioni veloci, audio pulito |
| `large-v3-turbo` | alta | media | **default consigliato** — miglior compromesso |
| `large-v3` | massima | lenta | audio difficile, accenti, rumore |
| `small` / `base` | bassa | veloce | bozze rapide, file lunghi |

## Comportamento
- Default output in `<cartella-del-file>/transcriptions/`.
- In modalità cartella **salta** i file già trascritti (a meno di `--overwrite`).
- La prima volta che usi un modello, Whisper lo scarica una tantum (turbo ≈ 1.5 GB) in `~/.cache/whisper`.
- `fp16` disattivato automaticamente (sicuro su CPU).

## Workflow consigliato per l'agent
1. Conferma il **path** del file/cartella e i **formati** voluti (testo, sottotitoli, o entrambi).
2. Lancia lo script con `run_in_background: true` se il file è lungo (la trascrizione su CPU può richiedere parecchi minuti).
3. A fine run, riporta il percorso della cartella `transcriptions/` e, se utile, leggi il `.txt` per dare una sintesi.

## Bonus: video da YouTube/online
Se serve scaricare prima un video online (richiede `yt-dlp`, installabile con `pip install yt-dlp`):
```powershell
yt-dlp -x --audio-format mp3 -o "C:\path\%(title)s.%(ext)s" "<URL>"
```
Poi passa l'mp3 risultante allo script di trascrizione.
