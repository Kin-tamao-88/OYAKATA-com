# 営業資料「なぜ集客に強いのか」 引き継ぎメモ

親方ドットコムの営業資料(A4横・6ページ)。PPTX(編集用)とPDF(配布用)を `python-pptx` で生成している。
再開するときは、Claude Codeに「`docs/sales-deck/HANDOFF.md` を読んで資料作成を再開して」と伝える。

## 成果物
- `oyakata-sales-deck.pptx` / `oyakata-sales-deck.pdf` / `screenshots/page1〜6.png`
- 生成元: `source/build.py`(全ページの組版)、`source/meta_data.py`(Meta広告の日次実績。P5の数値はここから集計)
- 素材: `source/assets/`(ロゴ、塗和・匠美のLPスクリーンショット切り出し)

## ページ構成
1. 仕組み(制作で終わる一般的な流れ vs 6工程+改善ループ)
2. 反響が出る4つの施策
3. 制作事例 塗和(PC/SP+工夫6点)
4. 制作事例 匠美塗装(PC/SP+作り分けの比較表)
5. データ(自社Meta広告の実績 / 実配信広告 / 塗和は制作事例と明記)
6. 6つの支援機能+自社LPの改善履歴

## 再生成の手順
```
cd docs/sales-deck
python3 source/build.py                              # PPTX生成
soffice --headless --convert-to pdf oyakata-sales-deck.pptx   # PDF生成(LibreOffice)
```
必要: `python-pptx`、`lxml`、広告画像を差し込む場合は `Pillow`、PDF変換に LibreOffice(`soffice`)。

### Windowsで再生成する場合
- 既定フォントは macOS 標準の「Hiragino Sans」「DIN Condensed」。Windowsには無いので環境変数で差し替える。
  例(PowerShell): `$env:DECK_JP_FONT="Yu Gothic"; $env:DECK_NUM_FONT="Bahnschrift Condensed"; python source/build.py`
- フォントが変わると字幅が変わり、改行位置や重なりがずれる。PDFを書き出して全ページ目視で確認し、`build.py` の座標・文字数を調整すること。
- 配布用PDFは、フォントが揃ったMacで書き出したものが基準。

## 未完了(最優先)
1. **P5: Metaの「結果」のコンバージョンイベント名が未特定**
   - イベント名は Apps Script のスクリプトプロパティ `META_RESULT_ACTION_TYPE` にあり、リポジトリには無い。
   - 現在は暫定の名称「広告経由の成果」。特定できたら `build.py` の `RESULT_LABEL` と `RESULT_DEF` の2行を書き換える。
   - 「問い合わせ」と呼べるのは、イベントがフォーム送信などの場合だけ。
2. **P5: 実際に配信した広告クリエイティブの画像が未入手**
   - 現在は破線の「差し込み位置」が3つ。
   - `source/assets/ad_creative_1.png` 〜 `ad_creative_3.png`(最大3枚)を置いて再生成すると自動で入る。

## 数値の取り扱いルール(守ること)
- クリック・LP閲覧と、問い合わせ・成果を混同しない。
- P5の数値は「親方ドットコム自社LPのMeta広告」の実績。塗和・匠美は制作事例であり、獲得実績として見せない(P5に明記済み)。
- 取得できない実績は載せない。商談・成約・工事会社の広告費は未集計のため非掲載。
- 営業台帳の個別リード(社名・氏名)は資料に出さない。

## 確定している数値(P5、2026/9/4〜11/12、70日間)
- 広告費 ¥406,221 / 表示 542,723 / リンククリック 2,955 / LP閲覧 2,115 / 成果 113件 / CPA ¥3,595
- 集計は `meta_data.py` の `agg()`。元データは営業台帳「① 日次広告実績」(11/13以降は広告費0円)。
- 参考(資料からは外した): 月別CPAは9月¥2,640 / 10月¥3,832 / 11月(〜12日)¥8,140。10/23以降はVer2キャンペーンで単価が上昇。
- 参考(資料からは外した): 営業台帳のフォーム問い合わせは23件(9/10〜12/3、営業メール1件除く)、うちMeta広告のUTM付きは11件。

## 設計上の判断
- ブランド: 黒・黄(#FFCC00)・白。ロゴは `src/assets/images/logos/logo-mark2.webp` をトリミングして使用。
- 塗和の「集客上の課題」「設計意図」は、実際の相談記録ではなくLPからの推定(ページ上も「設計時の前提」と表記)。
- 塗和LPはLINE導線が未設定のため、P3の計測説明は電話クリックとフォーム送信のみ。
- 掲載を見送った案件: トータルクリーンプロ(noindexのプロトタイプで、文言・価格が仮設定のため)。
- 塗和・匠美のスクリーンショットは `~/.claude/design-system/approved/` のタイルから切り出したもの(元画像は変更していない)。
- 他社(ワークステック)の運用レポートは削除済み。資料に使わない。
