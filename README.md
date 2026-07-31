# Apple Podcasts Downloader

A clean, modern desktop application built with Python, CustomTkinter, and `yt-dlp` to download M4A audio from Apple Podcasts links.

---

## Features

* **Simple URL Input:** Paste any standard Apple Podcast URL to extract the episode.
* **Clean Audio Downloads:** Downloads high-quality M4A audio files directly.
* **Automatic File Naming:** Cleans up Unicode characters and automatically formats filenames as `[Show Name] - [Episode Title].m4a`.
* **Real-time Progress:** Live progress bar tracking download percentage.
* **Modern Dark UI:** Native desktop interface powered by CustomTkinter.
* **Cross-Platform:** Pre-compiled executables available for macOS and Windows.

---

## Download

Pre-built executables for macOS and Windows are available directly in this repository:

1. Go to the **[Actions](../../actions)** tab.
2. Click on the latest successful workflow run.
3. Scroll down to the **Artifacts** section at the bottom of the page.
4. Download the version for your operating system:
   * **macOS:** Download `Apple-Podcasts-Downloader-macOS` and open `Apple Podcasts Downloader.app`
   * **Windows:** Download `Apple-Podcasts-Downloader-Windows` and run `Apple Podcasts Downloader.exe`

> **Note for macOS users:** On first launch, you may need to right-click `Apple Podcasts Downloader.app` and choose **Open** to bypass macOS Gatekeeper for unsigned applications.

---

## Local Development & Setup

If you prefer to run or build the application from source:

### Prerequisites

* Python 3.10 or higher
* `pip` package manager

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/apple-podcasts-downloader.git](https://github.com/YOUR_USERNAME/apple-podcasts-downloader.git)
   cd apple-podcasts-downloader