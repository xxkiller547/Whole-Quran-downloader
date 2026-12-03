# Whole Quran Downloader

A small command-line tool for listeners and learners who want a reciter's complete Quran recitation saved locally. Choose a reciter from the list supplied by MP3Quran; the script downloads the 114 surah audio files, attempts to download a Quran PDF, and uses FFmpeg to join the audio into one MP3.

## What it provides

- **Listen by surah:** Each surah is saved as its own numbered MP3, making it easy to replay a passage or listen in shorter sessions.
- **Listen continuously:** When all 114 audio files are available and FFmpeg succeeds, the script creates a single MP3 containing the complete recitation.
- **A PDF to accompany study:** The script attempts to save a Quran PDF alongside the audio. Check the source and edition suit your needs.
- **A simple study aid:** Learners can use the separate tracks for repeated listening and revision. This tool does not provide translations, tafsir, tajwid instruction, or progress tracking.

## Requirements

- Python 3
- An internet connection
- FFmpeg installed and available on your `PATH` to create the combined MP3
- The Python `requests` package

Check that FFmpeg is available by running:

```text
ffmpeg -version
```

If the command is not recognized, install FFmpeg for your operating system and make sure its executable is on your `PATH`. The individual surah downloads do not require FFmpeg.

## Run

From the project directory, install the script's Python dependency and start the downloader:

```bash
python -m pip install requests
python main.py
```

On some systems, use `python3` instead of `python`.

The script displays the available reciters. Enter the number for the reciter you want and wait for the downloads to finish. It fetches the first available mushaf audio source for that reciter.

## Downloaded files

Files are saved in a folder named for the selected reciter in the project directory:

```text
The_holy_Quran(recited by <reciter name>)/
├── surahs list/
│   ├── 001.mp3
│   ├── 002.mp3
│   └── ... 114.mp3
├── The_full_holy_Quran.mp3
└── The_Holy_Quran.pdf
```

The individual tracks are retained after merging. The combined MP3 is created only if all 114 surah files exist and are non-empty and FFmpeg can process them. Existing files with the same names may be overwritten when you run the script again.

## Tips for listeners and learners

- Start with the individual surah tracks if you prefer shorter listening sessions.
- Replay a track or selected section for listening practice and revision.
- Use a trusted mushaf and, where helpful, a reliable translation or qualified teacher alongside the recitation. Audio alone is not a substitute for Quranic text or instruction.
- Confirm that the downloaded recitation and PDF match the reciter, edition, and learning needs you intended.

## Troubleshooting

- **The reciter list does not load:** Check your internet connection and try again later; the list comes from the MP3Quran API.
- **A surah fails to download:** The script reports the failed surah. The combined MP3 is not created unless every surah file is present and non-empty. Run the script again to retry.
- **The combined MP3 is missing:** Install FFmpeg and ensure `ffmpeg` is available on your `PATH`, then run the script again.
- **The PDF is missing:** PDF downloading is best-effort and depends on the configured archive source being reachable.

## Sources

- Reciter list and audio: [MP3Quran](https://www.mp3quran.net/)
- Quran PDF download source: [Internet Archive](https://archive.org/download/quran-madinah/quran-madina.pdf)

Please follow the terms and conditions of the sources when downloading or sharing their files.