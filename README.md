# Apple Podcast Downloader

A clean, modern desktop application built with Python, CustomTkinter, and `yt-dlp` to download M4A audio from Apple Podcast links.

---

## Features

* **Simple URL Input:** Paste any standard Apple Podcast URL to extract the episode.
* **Clean Audio Downloads:** Downloads high-quality M4A audio files directly to your Downloads folder.
* **Automatic File Naming:** Cleans up Unicode characters and automatically formats filenames as `[Show Name] - [Episode Title].m4a`.
* **Real-time Progress:** Live progress bar tracking download percentage.
* **Modern Dark UI:** Native desktop interface powered by CustomTkinter.
* **Cross-Platform:** Pre-compiled executables available for macOS and Windows.

---

## Download

Pre-built executables for macOS and Windows are available on the **[Latest Release](https://github.com/mj-felix/apple-podcast-downloader/releases/latest)** page:

1. Head to the **[Releases](https://github.com/mj-felix/apple-podcast-downloader/releases)** section.
2. Under **Assets**, download the version for your operating system:
   * **macOS:** Download `Apple-Podcast-Downloader-macOS.zip`, extract it, and open `Apple Podcast Downloader.app`
   * **Windows:** Download `Apple-Podcast-Downloader-Windows.exe` and run it directly.

> **Note for macOS users:** On first launch, macOS will block the app because it is unsigned. To open it, go to **System Settings > Privacy & Security**, scroll down to find the security notice for the app, and click **Open Anyway**.

---

## Local Development & Setup

If you prefer to run or build the application from source:

### Prerequisites

* Python 3.10 or higher
* `pip` package manager

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/mj-felix/apple-podcast-downloader.git](https://github.com/mj-felix/apple-podcast-downloader.git)
   cd apple-podcast-downloader