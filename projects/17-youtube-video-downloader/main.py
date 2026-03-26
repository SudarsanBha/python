from yt_dlp import YoutubeDL
import tkinter as tk
from tkinter import filedialog

def download_video(url, save_path):
    try:
        ydl_opts = {
            'format': 'best[ext=mp4]',
            'outtmpl': f'{save_path}/%(title)s.%(ext)s',
        }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("Video downloaded successfully!")
    
    except Exception as e:
        print(e)

# url = "https://youtu.be/8pdHwlZXDd0"
# save_path = "C:/Users/Sudarsan/OneDrive/Desktop/python"

# download_video(url, save_path)

def open_file_dialog():
    folder = filedialog.askdirectory()
    if folder:
        print(f"Selected folder: {folder}")
    
    return folder


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    video_url = input("Please enter a Youtube url: ")
    save_dir = open_file_dialog()

    if not save_dir:
        print("Invalid save location.")
    else:
        print("Started Download....")
        download_video(video_url, save_dir)