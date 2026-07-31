import os
import re
import threading
import unicodedata
from pathlib import Path
import customtkinter as ctk
from tkinter import messagebox
from yt_dlp import YoutubeDL

# Set appearance mode and default color theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


def sanitize_filename(filename: str) -> str:
    """Normalizes Unicode characters, collapses multiple spaces, and removes invalid path characters."""
    filename = unicodedata.normalize("NFKC", filename)
    filename = re.sub(r'[\\/*?:"<>|]', "", filename)
    filename = re.sub(r"\s+", " ", filename)
    return filename.strip()


class PodcastDownloaderApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Configuration
        self.title("Apple Podcast Downloader")
        self.geometry("600x350")
        self.resizable(False, False)

        # Force window to the front on startup
        self.lift()
        self.attributes("-topmost", True)
        self.after(10, lambda: self.attributes("-topmost", False))
        self.focus_force()

        # Build UI
        self.create_widgets()

    def create_widgets(self):
        # Card Container Frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Header Title
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="Podcast Downloader",
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        self.title_label.pack(pady=(20, 5))

        # Subtitle
        self.subtitle_label = ctk.CTkLabel(
            self.main_frame,
            text="Paste an Apple Podcast link to extract clean M4A audio",
            font=ctk.CTkFont(size=12),
            text_color="gray",
        )
        self.subtitle_label.pack(pady=(0, 15))

        # Input Field
        self.url_entry = ctk.CTkEntry(
            self.main_frame,
            placeholder_text="https://podcasts.apple.com/...",
            width=480,
            height=40,
            corner_radius=10,
        )
        self.url_entry.pack(pady=(0, 15))
        self.url_entry.focus()

        # Bind Enter / Return key to start download
        self.url_entry.bind(
            "<Return>", lambda event: self.start_download_thread())

        # Download Button
        self.download_btn = ctk.CTkButton(
            self.main_frame,
            text="Download Episode",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=200,
            corner_radius=10,
            command=self.start_download_thread,
        )
        self.download_btn.pack(pady=(0, 15))

        # Progress Bar
        self.progress = ctk.CTkProgressBar(
            self.main_frame, width=480, height=8)
        self.progress.pack(pady=(0, 12))
        self.progress.set(0)

        # Status Label
        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="Ready",
            font=ctk.CTkFont(size=12),
            text_color="gray",
            wraplength=500,
        )
        self.status_label.pack(padx=15)

    def start_download_thread(self):
        url = self.url_entry.get().strip()

        if not (
            url.startswith("https://podcasts.apple.com/")
            or url.startswith("http://podcasts.apple.com/")
        ):
            messagebox.showerror(
                "Invalid URL",
                "Please enter a valid Apple Podcast link\n(e.g., https://podcasts.apple.com/...)",
            )
            return

        # UI Updates during download setup
        self.download_btn.configure(state="disabled")
        self.progress.configure(mode="indeterminate")
        self.progress.start()
        self.status_label.configure(
            text="Fetching episode details...", text_color="#3B82F6"
        )

        # Run download logic in a background thread
        threading.Thread(target=self.download_podcast,
                         args=(url,), daemon=True).start()

    def update_progress(self, percent: float, status_text: str):
        """Thread-safe update method for progress bar and label."""
        self.progress.set(percent)
        self.status_label.configure(text=status_text, text_color="#D1D5DB")

    def download_hook(self, d):
        """Hook function passed to yt-dlp to track progress."""
        if d["status"] == "downloading":
            total_bytes = d.get("total_bytes") or d.get(
                "total_bytes_estimate") or 0
            downloaded_bytes = d.get("downloaded_bytes", 0)

            if total_bytes > 0:
                percent = downloaded_bytes / total_bytes
                percent_str = f"{int(percent * 100)}%"
                status_str = f"Downloading: {percent_str}"
            else:
                percent = 0
                status_str = "Downloading..."

            # Switch progress bar from indeterminate animation to real value mode
            if self.progress._mode != "determinate":
                self.progress.stop()
                self.progress.configure(mode="determinate")

            # Update UI safely on the main thread
            self.after(0, self.update_progress, percent, status_str)

    def download_podcast(self, podcast_url: str):
        try:
            # 1. Fetch Info
            info_opts = {"quiet": True, "no_warnings": True}
            with YoutubeDL(info_opts) as ydl:
                info = ydl.extract_info(podcast_url, download=False)

            series = info.get("series") or info.get("playlist_title") or ""
            title = info.get("title") or "Episode"

            cleaned_series = sanitize_filename(series) if series else ""
            cleaned_title = sanitize_filename(title)

            if cleaned_series:
                filename = f"{cleaned_series} - {cleaned_title}.m4a"
            else:
                filename = f"{cleaned_title}.m4a"

            # Set output path explicitly to user's Downloads folder
            downloads_dir = Path.home() / "Downloads"
            output_filepath = str(downloads_dir / filename)

            display_title = filename
            if len(display_title) > 90:
                display_title = display_title[:87] + "..."

            # 2. Download with Hook
            download_opts = {
                "format": "m4a/bestaudio/best",
                "outtmpl": output_filepath,
                "quiet": True,
                "no_warnings": True,
                "progress_hooks": [self.download_hook],
            }

            with YoutubeDL(download_opts) as ydl:
                ydl.download([podcast_url])

            # Success
            self.after(0, self.on_success, display_title)

        except Exception as e:
            # Error
            self.after(0, self.on_error, str(e))

    def on_success(self, display_title):
        self.progress.stop()
        self.progress.configure(mode="determinate")
        self.progress.set(1.0)
        self.download_btn.configure(state="normal")
        self.status_label.configure(
            text=f"✔ Downloaded: {display_title}", text_color="#10B981"
        )

    def on_error(self, error_msg):
        self.progress.stop()
        self.progress.configure(mode="determinate")
        self.progress.set(0)
        self.download_btn.configure(state="normal")
        self.status_label.configure(
            text="Download failed.", text_color="#EF4444")
        messagebox.showerror(
            "Error", f"Failed to download episode:\n{error_msg}")


if __name__ == "__main__":
    app = PodcastDownloaderApp()
    app.mainloop()
