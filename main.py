import requests
import subprocess
from pathlib import Path

# ============================================================
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
RECITERS_API_URL = "https://www.mp3quran.net/api/v3/reciters?language=eng"
QURAN_PDF_URL = "https://archive.org/download/quran-madinah/quran-madina.pdf"

# ============================================================
def DownloadQuranPdf(quran_dir: Path) -> None:
    pdf_path = quran_dir / "The_Holy_Quran.pdf"
    print("Downloading Quran PDF...")

    try:
        with requests.get(QURAN_PDF_URL, stream=True, timeout=120) as response:
            response.raise_for_status()
            with open(pdf_path, "wb") as pdf_file:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        pdf_file.write(chunk)

        if pdf_path.exists() and pdf_path.stat().st_size > 0:
            print(f"Saved Quran PDF to: {pdf_path}")
        else:
            print("Downloaded PDF was empty.")
            pdf_path.unlink(missing_ok=True)

    except requests.RequestException as error:
        print(f"Failed to download Quran PDF: {error}")
        pdf_path.unlink(missing_ok=True)
# ============================================================

def DownloadWholeQuran():
    response = requests.get(RECITERS_API_URL, timeout=30)
    response.raise_for_status()

    reciters = response.json()["reciters"]

    print("Available Reciters:")
    for index, reciter in enumerate(reciters, start=1):
        print(f" - {index}. {reciter['name']}")

    while True:
        try:
            index = int(input("Select a reciter by number: ")) - 1

            if 0 <= index < len(reciters):
                break

            print("Invalid selection.")

        except ValueError:
            print("Please enter a number.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    reciter_name = reciters[index]["name"]
    QURAN_DIR = BASE_DIR / f"The_holy_Quran(recited by {reciter_name})"
    QURAN_DIR.mkdir(parents=True, exist_ok=True)
    Suhra_DIR = QURAN_DIR / "surahs list"
    Suhra_DIR.mkdir(parents=True, exist_ok=True)

    base_url = reciters[index]["moshaf"][0]["server"].rstrip("/")

    successful_downloads = 0

    for surah_number in range(1, 115):
        surah_url = f"{base_url}/{surah_number}.mp3"
        surah_file_path = Suhra_DIR / f"{surah_number:03d}.mp3"

        try:
            surah_response = requests.get(surah_url,timeout=60)
            surah_response.raise_for_status()
            surah_file_path.write_bytes(surah_response.content)
            print(f"Downloaded Surah {surah_number:03d}")
            successful_downloads += 1

        except requests.RequestException as error:
            print(f"Failed Surah {surah_number:03d}: {error}")

    print(f"Successfully downloaded {successful_downloads}/114 surahs.")


    DownloadQuranPdf(QURAN_DIR)


    files = []
    for surah_number in range(1, 115):
        path = Suhra_DIR / f"{surah_number:03d}.mp3"

        if not path.exists():
            print(f"Missing Surah {surah_number:03d}")
            return
        if path.stat().st_size == 0:
            print(f"Empty file: {path.name}")
            return

        files.append(path)

# Generate FFmpeg concat list
    list_path = QURAN_DIR / "files.txt"

    with open(list_path, "w", encoding="utf-8") as file:
        for path in files:
            safe_rel = f"surahs list/{path.name}".replace("'", "'\\''")
            file.write(f"file '{safe_rel}'\n")

    output_path = QURAN_DIR / "The_full_holy_Quran.mp3"

    command = [
        "ffmpeg",
        "-hide_banner",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(list_path),
        "-map", "0:a:0",
        "-c:a", "copy",
        str(output_path),
    ]

    try:
        subprocess.run(
                command,
                cwd=QURAN_DIR,
                check=True,
            )
        print("Successfully merged all surahs!")

    except FileNotFoundError:
        print("FFmpeg is not installed or not found in PATH.")

    except subprocess.CalledProcessError:
        print("FFmpeg merging failed.")

    finally:
        list_path.unlink(missing_ok=True)

    DownloadQuranPdf(QURAN_DIR)
# ============================================================

if __name__ == "__main__":
    DownloadWholeQuran()
