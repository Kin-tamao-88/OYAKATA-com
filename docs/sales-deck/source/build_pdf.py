# -*- coding: utf-8 -*-
"""PPTX と PDF を一括生成する(Mac / Windows 共通)。

    cd docs/sales-deck
    python3 source/build_pdf.py          # Windows: py source\\build_pdf.py

1. source/build.py で oyakata-sales-deck.pptx を生成
2. LibreOffice (soffice) で PDF に変換
3. screenshots/page1〜6.png を PDF から書き出し(PyMuPDF があるとき)

固定の一時フォルダには依存しない。作業用フォルダは実行のたびに自動作成して削除する。
Mac の Homebrew 版 LibreOffice は fontconfig 経由でフォントを探し、設定が無いと
システムフォントが見えず日本語が欠ける。そのため fonts.conf を一時生成して渡す。
"""
import os, sys, shutil, subprocess, tempfile, platform

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
PPTX = os.path.join(ROOT, "oyakata-sales-deck.pptx")
PDF = os.path.join(ROOT, "oyakata-sales-deck.pdf")
SHOTS = os.path.join(ROOT, "screenshots")


def find_soffice():
    p = shutil.which("soffice") or shutil.which("libreoffice")
    if p: return p
    for c in (r"C:\Program Files\LibreOffice\program\soffice.exe",
              r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
              "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if os.path.exists(c): return c
    sys.exit("LibreOffice (soffice) が見つかりません。インストールしてください。")


def main():
    subprocess.check_call([sys.executable, os.path.join(HERE, "build.py")])
    env = dict(os.environ)
    with tempfile.TemporaryDirectory(prefix="deck_") as tmp:
        if platform.system() == "Darwin":
            conf = os.path.join(tmp, "fonts.conf")
            home = os.path.expanduser("~")
            with open(conf, "w", encoding="utf-8") as f:
                f.write('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>'
                        '<dir>/System/Library/Fonts</dir><dir>/System/Library/Fonts/Supplemental</dir>'
                        '<dir>/Library/Fonts</dir><dir>%s/Library/Fonts</dir>'
                        '<cachedir>%s/cache</cachedir></fontconfig>' % (home, tmp))
            env["FONTCONFIG_FILE"] = conf
        profile = "file:///" + os.path.join(tmp, "lo_profile").replace("\\", "/").lstrip("/")
        subprocess.check_call([find_soffice(), "-env:UserInstallation=" + profile, "--headless",
                               "--convert-to", "pdf", "--outdir", tmp, PPTX], env=env)
        shutil.copyfile(os.path.join(tmp, "oyakata-sales-deck.pdf"), PDF)
    print("saved", PDF)
    try:
        import fitz
    except ImportError:
        print("PyMuPDF が無いため screenshots は更新しません(pip install pymupdf)")
        return
    os.makedirs(SHOTS, exist_ok=True)
    doc = fitz.open(PDF)
    for i, pg in enumerate(doc):
        pg.get_pixmap(dpi=150).save(os.path.join(SHOTS, "page%d.png" % (i + 1)))
    print("saved screenshots", len(doc))


if __name__ == "__main__":
    main()
