#!/usr/bin/env bash

# Exit immediately if a command exits with a non-zero status
set -e

echo "🚀 Setting up Apple Podcast Downloader Git repository..."

# 1. Create directory structure
mkdir -p .github/workflows

# 2. Create .gitignore
cat << 'EOF' > .gitignore
# Python / Environment
__pycache__/
*.py[cod]
*$py.class
venv/
.venv/
env/
ENV/
*.egg-info/

# PyInstaller / Build Artifacts
build/
dist/
*.manifest
*.spec

# Downloaded Media Files
*.m4a
*.mp3
*.mp4

# OS generated files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
EOF
echo "✔ Created .gitignore"

# 3. Create requirements.txt
cat << 'EOF' > requirements.txt
customtkinter>=5.2.0
yt-dlp>=2024.0.0
pyinstaller>=6.0.0
EOF
echo "✔ Created requirements.txt"

# 4. Create README.md
cat << 'EOF' > README.md
# Apple Podcast Downloader (GUI)

A simple desktop application built with Python, `customtkinter`, and `yt-dlp` to download native M4A audio files from Apple Podcast URLs.

## Features
- Modern dark-mode GUI interface
- Clean filename sanitization (removes illegal characters & standardizes episode titles)
- Real-time download progress tracking
- Keyboard shortcuts (Press `Enter` to download)
- Non-blocking asynchronous multi-threaded downloads

## Running Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/apple-podcast-downloader.git](https://github.com/YOUR_USERNAME/apple-podcast-downloader.git)
   cd apple-podcast-downloader