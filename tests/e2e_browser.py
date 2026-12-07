#!/usr/bin/env python3
"""
Ende-zu-Ende-Test im echten Browser (optional, für Entwickler und Lehrpersonen).

Ablauf: Beispiel-Rohdaten erzeugen -> verkleinern -> CSV generieren -> CSV prüfen
-> CSV in SQLite importieren -> Galerie anzeigen. Legt Screenshots ab.

Voraussetzung:  python -m pip install playwright  &&  python -m playwright install chromium
                (oder vorhandenes Chrome über CHROME=/pfad/zu/chrome)
Start:          python tests/e2e_browser.py [screenshot-ordner]
"""

import os
import socket
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

import helpers  # noqa: E402


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main():
    from playwright.sync_api import sync_playwright

    shots = Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix="durchblick_e2e_"))
    shots.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="durchblick_db_"))
    db_path = work / "m141.db"
    cfg = helpers.sqlite_config(db_path, (ROOT / "durchblick.conf.yml").read_text(encoding="utf-8"))
    port = free_port()
    cfg = cfg.replace("port: 3000", f"port: {port}")
    (work / "durchblick.conf.yml").write_text(cfg, encoding="utf-8")
    os.environ["DURCHBLICK_CONFIG"] = str(work / "durchblick.conf.yml")

    import uvicorn
    import durchblick_web
    server = uvicorn.Server(uvicorn.Config(durchblick_web.app, host="127.0.0.1", port=port, log_level="warning"))
    threading.Thread(target=server.run, daemon=True).start()
    while not server.started:
        time.sleep(0.05)
    url = f"http://127.0.0.1:{port}/"

    with sync_playwright() as p:
        kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
        browser = p.chromium.launch(**kw)
        page = browser.new_page(viewport={"width": 1280, "height": 900}, accept_downloads=True)
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))

        page.goto(url)
        page.screenshot(path=str(shots / "01_start.png"), full_page=True)

        # Schritt 1: Rohdaten
        page.goto(url + "#werkstatt:compress")
        page.click("#cmpDemo")
        page.wait_for_selector("#cmpPreview:not([hidden])", timeout=60000)
        page.screenshot(path=str(shots / "02_rohdaten.png"), full_page=True)
        page.click("#cmpRun")
        page.wait_for_selector("#cmpResultCard:not([hidden])", timeout=120000)
        saved = page.text_content("#cmpResSaved")
        before, after = page.text_content("#cmpResBefore"), page.text_content("#cmpResAfter")
        print(f"Rohdaten: {page.text_content('#cmpResFiles')} Dateien, {before} -> {after} ({saved} gespart)")
        page.screenshot(path=str(shots / "03_rohdaten_fertig.png"), full_page=True)
        with page.expect_download() as dl:
            page.click("#cmpDownload")
        zip_path = work / dl.value.suggested_filename
        dl.value.save_as(zip_path)
        import zipfile
        with zipfile.ZipFile(zip_path) as z:
            assert z.testzip() is None
            media = [(i.filename, i.file_size) for i in z.infolist() if ".clip." in i.filename]
        print("Clips im ZIP:", ", ".join(f"{n.split('/')[-1]} ({s // 1024} KB)" for n, s in media))
        assert any(n.endswith((".webm", ".mp4")) for n, _ in media), "kein Videoclip"
        assert any(n.endswith((".weba", ".ogg", ".m4a")) for n, _ in media), "kein Audio-Ausschnitt"
        assert all(s < 400 * 1024 for _, s in media), "Clip zu gross"

        # Schritt 2: CSV generieren
        page.click("#cmpToGenerator")
        page.wait_for_selector("#filePreview:not([hidden])")
        page.fill("#userName", "Anna Beispiel")
        page.select_option("#birthYear", "2008")
        page.select_option("#birthMonth", "3")
        page.select_option("#birthDay", "14")
        page.screenshot(path=str(shots / "04_generieren.png"), full_page=True)
        page.click("#generateBtn")
        page.wait_for_selector("#resultCard:not([hidden])", timeout=120000)
        with page.expect_download() as dl:
            page.click("#downloadBtn")
        csv_path = work / dl.value.suggested_filename
        dl.value.save_as(csv_path)

        # Schritt 3: prüfen
        page.click("#checkGeneratedBtn")
        page.wait_for_selector("#checkResultCard:not([hidden])", timeout=120000)
        title = page.text_content("#bannerTitle")
        print("CSV-Prüfung:", title, "| Fehler:", page.text_content("#crErrors"))
        page.screenshot(path=str(shots / "05_pruefen.png"), full_page=True)
        assert page.text_content("#crErrors") == "0", "CSV hat Fehler"

        # Import und Galerie
        helpers.import_csv(csv_path.read_text(encoding="utf-8-sig"), db_path)
        page.goto(url + "#gallery")
        page.wait_for_selector(".gallery-item img", timeout=20000)
        page.wait_for_timeout(800)
        n = page.locator(".gallery-item").count()
        # kleine Bilder (bis 128 px) kantig, grössere normal
        bilder = page.eval_on_selector_all(".gallery-item img", """i => i.filter(x => x.complete && x.naturalWidth)
            .map(x => [x.naturalWidth, x.naturalHeight, x.classList.contains('pixelig')])""")
        assert bilder and all(p == (w <= 128 and h <= 128) for w, h, p in bilder), bilder
        print("Galerie: kleine Bilder kantig:", sum(p for _, _, p in bilder), "von", len(bilder))
        print("Galerie:", page.text_content("#gal-msg"))
        vid = page.locator(".gallery-item.is-video").first
        vid.hover()
        page.wait_for_timeout(1500)
        t = vid.locator("video").evaluate("v => v.currentTime")
        print("Videoclip spielt beim Darüberfahren, Zeit:", round(t, 2), "s")
        assert t > 0.2, "Videoclip spielt nicht"
        page.screenshot(path=str(shots / "06b_galerie_video.png"), full_page=True)
        page.locator(".gallery-item.is-audio").first.click()
        page.wait_for_selector(".dialog audio")
        page.wait_for_timeout(1200)
        dur = page.locator(".dialog audio").evaluate("a => [a.duration, a.currentTime, a.error && a.error.code]")
        print("Audio im Dialog (Dauer, Zeit, Fehler):", dur)
        assert dur[2] is None and dur[1] > 0.2, "Audio spielt nicht"
        assert dur[0] is not None and 2 < dur[0] < 12, "Audio-Ausschnitt ohne gültige Dauer"
        vdur = vid.locator("video").evaluate("v => v.duration")
        print("Dauer Videoclip:", round(vdur, 2), "s")
        assert 2 < vdur < 12, "Videoclip ohne gültige Dauer"
        page.screenshot(path=str(shots / "06c_audio_dialog.png"))
        page.keyboard.press("Escape")
        page.screenshot(path=str(shots / "06_galerie.png"), full_page=True)
        page.locator(".gallery-item.is-image").first.click()
        page.wait_for_selector(".dialog .preview-img")
        page.screenshot(path=str(shots / "07_dialog.png"))
        page.keyboard.press("Escape")

        page.goto(url + "#overview")
        page.wait_for_timeout(600)
        page.screenshot(path=str(shots / "08_uebersicht.png"), full_page=True)

        # Design-Vorlagen
        for theme in ["hell", "arcade", "terminal", "alpen"]:
            page.goto(url + "#design")
            page.click(f".theme-btn[data-theme={theme}]")
            page.goto(url + "#gallery")
            page.wait_for_timeout(700)
            page.screenshot(path=str(shots / f"09_theme_{theme}.png"))
        page.goto(url + "#design")
        page.click(".theme-btn[data-theme=standard]")
        page.click("#css-example")
        page.wait_for_timeout(400)
        page.screenshot(path=str(shots / "10_design.png"), full_page=True)
        page.goto(url + "#hilfe")
        page.screenshot(path=str(shots / "11_hilfe.png"), full_page=True)

        # Kundenauftrag «Fussball»: andere Benutzer, Gruppen und versteckte Pfade
        import csv
        import io
        std = list(csv.DictReader(io.StringIO(csv_path.read_text(encoding="utf-8-sig"))))
        assert any(r["path"].endswith("/Files/gamer/wesnoth-1.14.7/data/14032008.txt") for r in std)
        assert all(r["uid"] == "999" for r in std if "/Files/gamer/" in r["path"])
        page.goto(url + "#werkstatt:compress")
        auswahl = page.eval_on_selector_all("#werkstattAuftrag option", "o => o.map(x => x.value)")
        assert {"surseedata", "esport", "fussball", "minecraft"} <= set(auswahl), auswahl
        page.select_option("#werkstattAuftrag", "fussball")
        page.reload()
        page.goto(url + "#werkstatt:compress")
        assert page.input_value("#werkstattAuftrag") == "fussball", "Auftrag nicht gespeichert"
        assert page.input_value("#cmpUser") == "mitglied"
        page.click("#cmpDemo")
        page.wait_for_selector("#cmpPreview:not([hidden])", timeout=60000)
        page.click("#cmpRun")
        page.wait_for_selector("#cmpResultCard:not([hidden])", timeout=120000)
        page.click("#cmpToGenerator")
        page.wait_for_selector("#filePreview:not([hidden])")
        page.fill("#userName", "Anna Beispiel")
        page.select_option("#birthYear", "2008")
        page.select_option("#birthMonth", "3")
        page.select_option("#birthDay", "14")
        page.click("#generateBtn")
        page.wait_for_selector("#resultCard:not([hidden])", timeout=120000)
        with page.expect_download() as dl:
            page.click("#downloadBtn")
        fb_path = work / ("fussball_" + dl.value.suggested_filename)
        dl.value.save_as(fb_path)
        fb = list(csv.DictReader(io.StringIO(fb_path.read_text(encoding="utf-8-sig"))))
        mitglied = [r for r in fb if "/Files/mitglied/" in r["path"]]
        assert mitglied and all((r["user"], r["uid"], r["group"], r["gid"], r["mode"]) ==
                                ("mitglied", "3003", "mitglieder_L", "302", "0o100770") for r in mitglied)
        assert any(r["path"].endswith("/Files/mitglied/saisonarchiv/statistik/14032008.txt") for r in fb)
        assert any(r["path"].endswith("/Files/praesident/protokolle/hidden/14032008.html") and r["uid"] == "3001"
                   for r in fb)
        assert not any("wesnoth" in r["path"] or r["user"] == "gamer" for r in fb)
        page.click("#checkGeneratedBtn")
        page.wait_for_selector("#checkResultCard:not([hidden])", timeout=120000)
        print("Fussball-CSV:", page.text_content("#bannerTitle"), "| Fehler:", page.text_content("#crErrors"),
              "| Warnungen:", page.text_content("#crWarns"))
        page.screenshot(path=str(shots / "12_auftrag_fussball.png"), full_page=True)
        assert page.text_content("#crErrors") == "0" and page.text_content("#crWarns") == "0"
        # dieselbe CSV mit dem Standardauftrag prüfen -> Hinweis auf den passenden Auftrag
        page.select_option("#werkstattAuftrag", "surseedata")
        page.reload()
        page.goto(url + "#werkstatt:check")
        page.set_input_files("#csvInput", str(fb_path))
        page.click("#checkBtn")
        page.wait_for_selector("#checkResultCard:not([hidden])", timeout=120000)
        text = page.text_content("#viewCheck")
        assert "passt zum Auftrag «Fussballverein" in text or "passt zu «Fussballverein" in text, "kein Hinweis"
        print("Falscher Auftrag erkannt: ok")
        page.select_option("#werkstattAuftrag", "surseedata")

        browser.close()
    server.should_exit = True
    bad = [e for e in errors if "favicon" not in e]
    print("Konsolenfehler:", bad or "keine")
    print("Screenshots:", shots)
    assert n >= 20, "zu wenige Bilder in der Galerie"
    assert not bad
    print("E2E: OK")


if __name__ == "__main__":
    main()
