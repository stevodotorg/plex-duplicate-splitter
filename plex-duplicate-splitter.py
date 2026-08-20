#!/usr/bin/env python3
"""
Plex Duplicate Splitter
Scans Plex Media Server libraries for merged duplicates and splits them into distinct items.
"""

import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


def prompt_user_inputs():
    print("=" * 65)
    print("           Plex Media Server - Duplicate Splitter           ")
    print("=" * 65)
    print("Need your Plex Token?")
    print("  1. In Plex Web, click '...' on any media item -> Get Info -> View XML.")
    print("  2. Copy the token string at the very end of the URL: (X-Plex-Token=...)")
    print("  3. For full documentation, see README.md")
    print("-" * 65)

    # 1. Prompt for IP / Hostname
    default_ip = "127.0.0.1"
    raw_ip = input(f"Enter Plex Server IP or Hostname [Press Enter for {default_ip}]: ").strip()
    plex_ip = raw_ip if raw_ip else default_ip

    # Clean input if user pasted http:// or a trailing slash
    if plex_ip.startswith("http://"):
        plex_ip = plex_ip[7:]
    elif plex_ip.startswith("https://"):
        plex_ip = plex_ip[8:]
    plex_ip = plex_ip.rstrip("/")

    # 2. Prompt for Port
    default_port = "32400"
    raw_port = input(f"Enter Plex Port [Press Enter for {default_port}]: ").strip()
    plex_port = raw_port if raw_port else default_port

    # 3. Prompt for Token (Visible plain-text input)
    while True:
        token = input("Enter your Plex Token: ").strip()
        if token:
            break
        print("[-] Plex Token cannot be empty. Please enter your token.")

    print("-" * 65)
    return plex_ip, plex_port, token


def fetch_xml(url, headers):
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return ET.fromstring(response.read())
    except urllib.error.HTTPError as e:
        print(f"[-] HTTP Error {e.code}: {e.reason}")
    except urllib.error.URLError as e:
        print(f"[-] Connection failed: {e.reason}")
    except Exception as e:
        print(f"[-] Unexpected error: {e}")
    return None


def main():
    plex_ip, plex_port, plex_token = prompt_user_inputs()
    base_url = f"http://{plex_ip}:{plex_port}"
    headers = {"X-Plex-Token": plex_token, "Accept": "application/xml"}

    print(f"Connecting to Plex at {base_url}...")
    sections_xml = fetch_xml(f"{base_url}/library/sections", headers)
    if sections_xml is None:
        print("[-] Could not connect or authenticate.")
        print("    Please check the IP, Port, and Token, then try again.")
        sys.exit(1)

    libraries = []
    for directory in sections_xml.findall("./Directory"):
        lib_type = directory.get("type")
        if lib_type in ("movie", "show"):
            libraries.append({
                "id": directory.get("key"),
                "title": directory.get("title"),
                "type": lib_type,
            })

    if not libraries:
        print("[-] No Movie or TV Show libraries found.")
        sys.exit(0)

    print(f"[+] Found {len(libraries)} eligible library section(s):")
    for lib in libraries:
        print(f"    - Section ID {lib['id']}: {lib['title']} ({lib['type']})")
    print("-" * 65)

    all_duplicates = []
    for lib in libraries:
        print(f"[*] Scanning '{lib['title']}' for merged duplicates...")
        dup_url = f"{base_url}/library/sections/{lib['id']}/all?duplicate=1"
        dup_xml = fetch_xml(dup_url, headers)

        if dup_xml is None:
            continue

        items = dup_xml.findall("./Video") + dup_xml.findall("./Directory")
        if not items:
            print(f"    -> No duplicates found in '{lib['title']}'.")
            continue

        print(f"    -> Found {len(items)} merged title(s) in '{lib['title']}':")
        for item in items:
            rating_key = item.get("ratingKey")
            title = item.get("title")
            year = item.get("year", "N/A")
            all_duplicates.append({
                "ratingKey": rating_key,
                "title": title,
                "year": year,
                "library": lib["title"],
            })
            print(f"       * {title} ({year}) [ratingKey: {rating_key}]")

    print("-" * 65)
    if not all_duplicates:
        print("[+] All libraries clean. No merged duplicates to split!")
        sys.exit(0)

    print(f"[!] Total merged items found: {len(all_duplicates)}")
    choice = input("\nDo you want to split ALL of these items apart? (y/n): ").strip().lower()

    if choice not in ("y", "yes"):
        print("[-] Operation cancelled. No changes were made.")
        sys.exit(0)

    print("\nExecuting splits...")
    print("=" * 65)
    success_count = 0
    fail_count = 0

    for idx, item in enumerate(all_duplicates, start=1):
        print(f"[{idx}/{len(all_duplicates)}] Splitting: {item['title']} ({item['year']})... ", end="", flush=True)
        split_url = f"{base_url}/library/metadata/{item['ratingKey']}/split?X-Plex-Token={plex_token}"
        split_req = urllib.request.Request(split_url, headers=headers, method="PUT")

        try:
            with urllib.request.urlopen(split_req, timeout=15) as resp:
                if resp.status in (200, 201):
                    print("SUCCESS")
                    success_count += 1
                else:
                    print(f"FAILED (Status: {resp.status})")
                    fail_count += 1
        except Exception as e:
            print(f"FAILED ({e})")
            fail_count += 1

    print("=" * 65)
    print(f"Done! Successfully split: {success_count} | Failed: {fail_count}")


if __name__ == "__main__":
    main()
