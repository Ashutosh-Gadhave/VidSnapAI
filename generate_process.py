# This file looks for new folders inside user uploads and converts them to reel if they are not already converted
import os
import subprocess
import time

from text_to_audio import text_to_speech_file


def text_to_audio(folder: str) -> None:
    print("TTA - ", folder)
    desc_path = os.path.join("user_uploads", folder, "desc.txt")
    if not os.path.exists(desc_path):
        raise FileNotFoundError(f"Missing description file for {folder}")

    with open(desc_path, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        raise ValueError(f"Description text is empty for {folder}")

    text_to_speech_file(text, folder)


def create_reel(folder: str) -> None:
    input_path = os.path.join("user_uploads", folder, "input.txt")
    audio_path = os.path.join("user_uploads", folder, "audio.mp3")
    output_path = os.path.join("static", "reels", f"{folder}.mp4")

    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Missing input file list for {folder}")
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Missing audio file for {folder}")

    command = (
        f'ffmpeg -f concat -safe 0 -i "{input_path}" -i "{audio_path}" '
        f'-vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" '
        f'-c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p "{output_path}"'
    )
    subprocess.run(command, shell=True, check=True)
    print("CR - ", folder)


def load_done_folders() -> set[str]:
    if not os.path.exists("done.txt"):
        return set()
    with open("done.txt", "r", encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def mark_done(folder: str) -> None:
    with open("done.txt", "a", encoding="utf-8") as f:
        f.write(folder + "\n")


if __name__ == "__main__":
    while True:
        print("Processing queue...")
        done_folders = load_done_folders()
        folders = sorted(os.listdir("user_uploads")) if os.path.exists("user_uploads") else []

        for folder in folders:
            if folder in done_folders or folder.startswith("."):
                continue
            try:
                text_to_audio(folder)
                create_reel(folder)
                mark_done(folder)
            except Exception as exc:
                print(f"Failed for {folder}: {exc}")

        time.sleep(4)