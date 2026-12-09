# 営業資料「なぜ集客に強いのか」 引き継ぎメモ

親方ドットコムの営業資料(A4横・表紙+本編6ページ=全7ページ)。**7ページ構成で確定済み**(2026-12-09)。
PPTX(編集用)とPDF(配布用)を `python-pptx` で生成している。
再開するときは、Claude Codeに「`docs/sales-deck/HANDOFF.md` を読んで資料作成を再開して」と伝える。

## 成果物
- `oyakata-sales-deck.pptx` / `oyakata-sales-deck.pdf` / `screenshots/page1〜7.png`(PDFから書き出した確認用画像)
- 生成元: `source/build.py`(全ページの組版)
- 一括生成: `source/build_pdf.py`(PPTX → PDF → screenshots)
- 素材: `source/assets/`(ロゴ、塗和・匠美のLPスクリーンショット切り出し、表紙用素材)
- 表紙素材の生成: `source/make_cover_assets.py`(反転ロゴ `logo_lockup_rev.png`、表紙写真 `cover_fv.jpg`。出力はコミット済みなので通常は再実行不要)
- `source/meta_data.py`: 旧版P5(自社Meta広告の実績)用。現在の資料からは使っていない(参照用に残置)

## ページ構成
1. 表紙(黒背景+黄。「工事会社の集客を、もっと強く。」/ 親方ドットコムの集客支援・制作事例。LPのFV写真を暗くして右に配置。写真が不要なら `build.py` の表紙ブロックから `cover_fv.jpg` の1行を消す)
2. 仕組み(制作で終わる一般的な流れ vs 6工程+改善ループ)
3. 反響が出る4つの施策
4. 制作事例 塗和(PC/SP+工夫6点)
5. 制作事例 匠美塗装(PC/SP+作り分けの比較表)
6. 外壁塗装業界の集客モデル(Google検索広告を前提とした参考試算+塗和LPのPC/SP)
7. 6つの支援機能+自社LPの改善履歴

## P6(外壁塗装業界の集客モデル)の内容(確定)
- サブタイトル: 弊社の広告運用経験をもとにした参考試算。Google検索広告を前提とした試算モデルと明記
- 大きく表示: 反響獲得件数 25件 / 反響獲得単価 ¥16,249
- 内訳: 広告費 ¥406,221 / 運用期間 70日間 / 平均クリック単価 ¥850 / クリック数 478件 / 問い合わせ率 5.23% / 月間反響目安 約11件
- 整合: 406,221÷25=16,249、25÷478=5.23%、25÷70×30≒11
- 載せないもの: インプレッション、CTR、LP閲覧数、Meta広告の記述、契約件数・成約率・受注金額、広告画像の枠
- 右側は塗和LPのPC・SPと、設計の要点3つ(P3の内容から要約)

## 再生成の手順(Mac・Windows共通)
```
pip install -r docs/sales-deck/source/requirements.txt
cd docs/sales-deck
python3 source/build_pdf.py        # Windows: py source\build_pdf.py
```
- PPTX生成 → LibreOfficeでPDF変換 → `screenshots/page1〜7.png` 更新までを一度に行う。固定の一時フォルダには依存しない(実行ごとに自動作成・削除)。
- 必要: Python 3、`source/requirements.txt` のライブラリ、LibreOffice(`soffice`)。PyMuPDFが無い場合、screenshotsは更新されない。
- 個別に動かす場合: `python3 source/build.py`(PPTXのみ)。

### Macの注意
- Homebrew版LibreOfficeはfontconfigでフォントを探し、設定が無いとシステムフォントが見えず日本語が欠ける(明朝系に化ける)。`build_pdf.py` が `fonts.conf` を一時生成して渡すので、通常は気にしなくてよい。
- 既定フォントは macOS 標準の「Hiragino Sans」「DIN Condensed」。PDFでは Hiragino Sans W4/W7 で出力される(旧版のW3/W6より僅かに太い。レイアウトへの影響は確認済みで許容)。

### Windowsの注意
- 「Hiragino Sans」「DIN Condensed」が無いので環境変数で差し替える。
  例(PowerShell): `$env:DECK_JP_FONT="Yu Gothic"; $env:DECK_NUM_FONT="Bahnschrift Condensed"; py source\build_pdf.py`
- フォントが変わると字幅が変わり、改行位置や重なりがずれる。PDFを全ページ目視し、`build.py` の座標・文字数を調整すること。
- 配布用PDFは、フォントが揃ったMacで書き出したものを基準にする。

## 数値の取り扱いルール(守ること)
- P6は「弊社の広告運用経験をもとにした参考試算」。実績の保証ではなく、塗和の獲得実績としても見せない。
- 営業台帳の個別リード(社名・氏名)は資料に出さない。
- 他社(ワークステック)の運用レポートは資料に使わない。

## 設計上の判断
- ブランド: 黒・黄(#FFCC00)・白。ロゴは `src/assets/images/logos/logo-mark2.webp` をトリミングして使用。
- 塗和の「集客上の課題」「設計意図」は、実際の相談記録ではなくLPからの推定(ページ上も「設計時の前提」と表記)。
- 塗和LPはLINE導線が未設定のため、P3の計測説明は電話クリックとフォーム送信のみ。
- 掲載を見送った案件: トータルクリーンプロ(noindexのプロトタイプで、文言・価格が仮設定のため)。
- 塗和・匠美のスクリーンショットは `~/.claude/design-system/approved/` のタイルから切り出したもの(元画像は変更していない)。
