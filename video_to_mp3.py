#Converts the videos to mp3
import os
import subprocess

files = os.listdir("videos")

os.makedirs("audios", exist_ok=True)

for file in files:
    # Extract tutorial number
    tutorial_number = (
        file.split(" [")[0].split(" #")[1]
        if " #" in file
        else file.split(".")[0]
    )

    # Extract file name
    file_name = (
        file.split(" | ")[1]
        if " | " in file
        else file
    )

    file_name = os.path.splitext(file_name)[0]

    print(tutorial_number, file_name)

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", f"videos/{file}",
        f"audios/{tutorial_number}_{file_name}.mp3"
    ])

