# 🎬 Plex Duplicate Splitter
### *Automatic Batch Un-Merging for Movies & TV Shows in Plex Media Server*

A fast, lightweight, and **zero-dependency** Python tool that automatically finds and batch-splits all merged duplicates (movies and TV shows) across your Plex Media Server libraries.

[![Python Version](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![Dependencies](https://img.shields.io/badge/dependencies-none%20(pure%20standard%20library)-brightgreen.svg)]()
[![Plex API](https://img.shields.io/badge/plex-REST%20API-e5a00d.svg)](https://plex.tv)
[![GitHub Pages](https://img.shields.io/badge/docs-GitHub%20Pages-blueviolet.svg)](https://stevodotorg.github.io/plex-duplicate-splitter/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

---

## 🌐 Live Web Guide & Documentation

Visit the interactive web documentation: **[https://stevodotorg.github.io/plex-duplicate-splitter/](https://stevodotorg.github.io/plex-duplicate-splitter/)**

---

## ⚡ Why Use This?

When Plex detects multiple files matching the same title (different cuts, resolutions, releases, or editions), it frequently merges them into a single poster with a small number badge in the corner.

Un-merging them manually via the Plex Web UI requires opening each item one-by-one, clicking `...`, selecting **Split Apart**, and confirming. If you have dozens or hundreds of merged duplicates, this is tedious and time-consuming.

**Plex Duplicate Splitter** automates this entire process: it queries your server's libraries for duplicates, presents a summary of what it found, and cleanly splits all of them in a single batch.

---

## ✨ Features

- 🚀 **Zero External Dependencies:** Built entirely with Python's standard library (`urllib`, `xml.etree`, `sys`). No `pip install`, virtualenvs, or 3rd-party packages required.
- 💡 **Interactive Prompts with Defaults:** Just press <kbd>Enter</kbd> to accept default localhost settings (`127.0.0.1:32400`), or enter remote server credentials.
- 🛡️ **Safety Confirmation:** Displays every duplicate found (title, release year, rating key, and library section) and requires explicit confirmation before executing any API changes.
- 📺 **Multi-Library Support:** Automatically discovers and processes both Movie and TV Show libraries.
- 📊 **Real-time Progress:** Displays live status and success/fail counts for each split operation.

---

## 🔑 How to Find Your Plex Token

Your Plex Token (`X-Plex-Token`) grants access to your server's API. Here is how to find it in under 30 seconds:

1. Open **Plex Web** in your browser.
2. Navigate to **any** media item (movie or TV show episode).
3. Click the **`...` (More Actions)** menu on the item page.
4. Click **Get Info**.
5. In the bottom-left corner of the modal, click **View XML**.
6. Look at the URL in your browser's address bar. Your token is the value at the very end:
   ```text
   https://.../library/metadata/12345?X-Plex-Token=YOUR_TOKEN_HERE
   ```
7. Copy the `YOUR_TOKEN_HERE` string and paste it when prompted by the script.

> [!TIP]
> For official instructions, see the [Plex Support Article on Finding Server Tokens](https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/).

---

## 🚀 Quick Start

### 1. Clone or Download
```bash
git clone https://github.com/stevodotorg/plex-duplicate-splitter.git
cd plex-duplicate-splitter
```
*(Or simply download `plex-duplicate-splitter.py` directly).*

### 2. Run the Script
```bash
python3 plex-duplicate-splitter.py
```

### 3. Follow the Prompts
```text
=================================================================
           Plex Media Server - Duplicate Splitter           
=================================================================
Need your Plex Token?
  1. In Plex Web, click '...' on any media item -> Get Info -> View XML.
  2. Copy the token string at the very end of the URL: (X-Plex-Token=...)
  3. For full documentation, see README.md
-----------------------------------------------------------------
Enter Plex Server IP or Hostname [Press Enter for 127.0.0.1]: 
Enter Plex Port [Press Enter for 32400]: 
Enter your Plex Token: ********************
-----------------------------------------------------------------
Connecting to Plex at http://127.0.0.1:32400...
[+] Found 2 eligible library section(s):
    - Section ID 1: Movies (movie)
    - Section ID 2: TV Shows (show)
-----------------------------------------------------------------
[*] Scanning 'Movies' for merged duplicates...
    -> Found 2 merged title(s) in 'Movies':
       * Blade Runner (1982) [ratingKey: 4012]
       * Dune (2021) [ratingKey: 9541]
[*] Scanning 'TV Shows' for merged duplicates...
    -> No duplicates found in 'TV Shows'.
-----------------------------------------------------------------
[!] Total merged items found: 2

Do you want to split ALL of these items apart? (y/n): y

Executing splits...
=================================================================
[1/2] Splitting: Blade Runner (1982)... SUCCESS
[2/2] Splitting: Dune (2021)... SUCCESS
=================================================================
Done! Successfully split: 2 | Failed: 0
```

---

## ⚙️ How It Works Under the Hood

1. **Discovery:** Calls `/library/sections` with your `X-Plex-Token` to enumerate all movie and TV libraries.
2. **Duplicate Detection:** Queries `/library/sections/{section_id}/all?duplicate=1` to find multi-item metadata groups.
3. **Batch Splitting:** Sends `PUT` requests to `/library/metadata/{ratingKey}/split` to trigger Plex's native split action on each merged item.

---

## ⚠️ Disclaimer

> [!CAUTION]
> **Use at your own risk.** This utility interacts directly with your Plex Media Server's REST API. The author is **not responsible** for any corrupted databases, lost metadata, unexpected media un-grouping, server downtime, or any other data loss that may occur from using this software.
>
> **Recommended Best Practice:** Always make a backup of your Plex database (`com.plexapp.plugins.library.db`) before running automated batch tools on your library.
>
> On most systems, your database is located in:
> - **Linux / Docker:** `Plex Media Server/Plug-in Support/Databases/`
> - **macOS:** `~/Library/Application Support/Plex Media Server/Plug-in Support/Databases/`
> - **Windows:** `%LOCALAPPDATA%\Plex Media Server\Plug-in Support\Databases\`

---

## 📄 License

This project is licensed under the [MIT License](LICENSE) — see the LICENSE file for details.
