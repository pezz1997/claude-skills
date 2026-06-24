#!/usr/bin/env python
"""
video-transcribe — Whisper (OpenAI) local transcription wrapper.

Transcribes local video/audio files (or a whole folder) to text and/or
subtitles using openai-whisper. Uses the Python API directly to avoid the
Windows cp1252 console bug and writes all output files as UTF-8.

Usage:
    python transcribe.py "<file-or-folder>" [options]

Options:
    --model NAME        Whisper model (default: large-v3-turbo)
                        tiny | base | small | medium | large-v3 | large-v3-turbo ...
    --language LANG     Spoken language (default: Italian). Use "auto" to detect.
    --formats LIST      Comma-separated output formats (default: txt,srt)
                        txt | srt | vtt | tsv | json | all
    --out DIR           Output directory (default: <input_dir>/transcriptions)
    --task TASK         transcribe (default) | translate (-> English)
    --overwrite         Re-transcribe even if output already exists
    --ext LIST          When input is a folder, file extensions to pick up
                        (default: mp4,mov,mkv,avi,webm,m4a,mp3,wav,flac,aac,ogg)
"""
import argparse
import os
import sys
from pathlib import Path

# Force UTF-8 so writing/printing non-Latin characters never crashes on Windows.
os.environ.setdefault("PYTHONUTF8", "1")
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

DEFAULT_EXTS = "mp4,mov,mkv,avi,webm,m4a,mp3,wav,flac,aac,ogg"


def log(msg: str) -> None:
    print(msg, flush=True)


def collect_inputs(target: Path, exts) -> list:
    if target.is_file():
        return [target]
    if target.is_dir():
        wanted = {e.lower().lstrip(".") for e in exts}
        files = [
            p for p in sorted(target.iterdir())
            if p.is_file() and p.suffix.lower().lstrip(".") in wanted
        ]
        return files
    return []


def main() -> int:
    ap = argparse.ArgumentParser(description="Transcribe video/audio with Whisper (local).")
    ap.add_argument("input", help="Path to a video/audio file OR a folder.")
    ap.add_argument("--model", default="large-v3-turbo")
    ap.add_argument("--language", default="Italian")
    ap.add_argument("--formats", default="txt,srt")
    ap.add_argument("--out", default=None)
    ap.add_argument("--task", default="transcribe", choices=["transcribe", "translate"])
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--ext", default=DEFAULT_EXTS)
    args = ap.parse_args()

    target = Path(args.input).expanduser()
    if not target.exists():
        log(f"ERROR: path not found: {target}")
        return 2

    inputs = collect_inputs(target, args.ext.split(","))
    if not inputs:
        log(f"ERROR: no audio/video files found at: {target}")
        return 2

    # Resolve output directory.
    base_dir = target.parent if target.is_file() else target
    out_dir = Path(args.out).expanduser() if args.out else base_dir / "transcriptions"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Resolve formats.
    fmts = [f.strip().lower() for f in args.formats.split(",") if f.strip()]
    if "all" in fmts:
        fmts = ["txt", "srt", "vtt", "tsv", "json"]

    language = None if args.language.lower() in ("auto", "none", "") else args.language

    log(f"Loading Whisper model '{args.model}' (first run downloads it once)...")
    import whisper
    from whisper.utils import get_writer

    model = whisper.load_model(args.model)
    log(f"Model loaded. {len(inputs)} file(s) to process. Output -> {out_dir}\n")

    ok, skipped, failed = 0, 0, 0
    for i, src in enumerate(inputs, 1):
        stem = src.stem
        # Skip if all requested outputs already exist (unless --overwrite).
        if not args.overwrite:
            existing = [(out_dir / f"{stem}.{f}").exists() for f in fmts]
            if existing and all(existing):
                log(f"[{i}/{len(inputs)}] SKIP (already done): {src.name}")
                skipped += 1
                continue

        log(f"[{i}/{len(inputs)}] Transcribing: {src.name}")
        try:
            result = model.transcribe(
                str(src),
                language=language,
                task=args.task,
                verbose=False,
                fp16=False,  # CPU-safe
            )
            for f in fmts:
                writer = get_writer(f, str(out_dir))
                writer(result, str(src))
            detected = result.get("language", language or "?")
            log(f"        done (lang={detected}) -> {', '.join(f'{stem}.{f}' for f in fmts)}")
            ok += 1
        except Exception as e:
            log(f"        FAILED: {e}")
            failed += 1

    log(f"\nDone. {ok} transcribed, {skipped} skipped, {failed} failed.")
    log(f"Output folder: {out_dir}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
