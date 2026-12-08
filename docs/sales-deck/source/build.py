# -*- coding: utf-8 -*-
"""親方ドットコム 営業資料「なぜ集客に強いのか」 PPTX生成スクリプト
   python3 build.py  ->  ../oyakata-sales-deck.pptx
   フォント: ヒラギノ角ゴ(Hiragino Sans) / 数字 DIN Condensed (macOS標準)
"""
import os
from pptx import Presentation
from pptx.util import Mm, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "..", "oyakata-sales-deck.pptx")

BLK = "111111"; YEL = "FFCC00"; WHT = "FFFFFF"
G1 = "333333"; G2 = "555555"; G3 = "8A8A8A"; LG = "E7E7E7"; LN = "CFCFCF"; PAPER = "F6F5F0"
JP = os.environ.get("DECK_JP_FONT", "Hiragino Sans"); NUM = os.environ.get("DECK_NUM_FONT", "DIN Condensed")
W, H = 297, 210
MX = 14

prs = Presentation()
prs.slide_width = Mm(W); prs.slide_height = Mm(H)
BLANK = prs.slide_layouts[6]


def rgb(h): return RGBColor.from_string(h)


def rect(s, x, y, w, h, fill=None, line=None, lw=0.75):
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Mm(x), Mm(y), Mm(w), Mm(h))
    st = sh._element.find(qn("p:style"))
    if st is not None: sh._element.remove(st)
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    else: sh.fill.background()
    if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
    else: sh.line.fill.background()
    return sh


def line(s, x1, y1, x2, y2, color=BLK, w=0.75, arrow=False, dash=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Mm(x1), Mm(y1), Mm(x2), Mm(y2))
    st = c._element.find(qn("p:style"))
    if st is not None: c._element.remove(st)
    c.line.color.rgb = rgb(color); c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    if dash:
        d = etree.SubElement(ln, qn("a:prstDash")); d.set("val", "dash")
    if arrow:
        t = etree.SubElement(ln, qn("a:tailEnd")); t.set("type", "triangle"); t.set("w", "med"); t.set("len", "med")
    return c


def text(s, x, y, w, h, paras, size=10, bold=False, color=G1, font=JP, align="l",
         ls=1.3, anchor="t", space=0):
    """paras: str | list[ str | list[(text, dict)] ]"""
    tb = s.shapes.add_textbox(Mm(x), Mm(y), Mm(w), Mm(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    if isinstance(paras, str): paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        para.line_spacing = ls
        if space and i > 0: para.space_before = Pt(space)
        runs = [(p, {})] if isinstance(p, str) else p
        for t, o in runs:
            r = para.add_run(); r.text = t
            f = r.font
            f.name = o.get("font", font); f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold); f.color.rgb = rgb(o.get("color", color))
            rPr = r._r.get_or_add_rPr()
            for tag in ("a:ea", "a:cs"):
                e = rPr.find(qn(tag))
                if e is None: e = etree.SubElement(rPr, qn(tag))
                e.set("typeface", o.get("font", font))
    return tb


def pic(s, name, x, y, w=None, h=None):
    kw = {}
    if w: kw["width"] = Mm(w)
    if h: kw["height"] = Mm(h)
    return s.shapes.add_picture(os.path.join(A, name), Mm(x), Mm(y), **kw)


def marker(s, x, y, n, fill=YEL, fg=BLK, d=5.4):
    rect(s, x, y, d, d, fill=fill)
    text(s, x, y, d, d, str(n), size=11, bold=True, color=fg, font=NUM, align="c", anchor="m", ls=1.0)


LOGO_W = 1030 / 264


def header(s, n, total, tag):
    pic(s, "logo_lockup.png", MX, 9, h=8.5)
    text(s, 150, 11, W - MX - 150, 6, tag, size=9, bold=True, color=G2, align="r")
    line(s, MX, 21, W - MX, 21, BLK, 1.2)
    text(s, MX, 199, 140, 5, "親方ドットコム｜工事会社の集客力 根拠資料", size=8, color=G2)
    text(s, W - MX - 40, 199, 40, 5, [[(str(n), {"font": NUM, "size": 11, "bold": True, "color": BLK}),
                                       (" / %d" % total, {"font": NUM, "size": 9, "color": G2})]], align="r")


TOTAL = 6

# =============================================================== P1
s = prs.slides.add_slide(BLANK)
pic(s, "logo_lockup.png", MX, 10, h=11)
text(s, 150, 13, W - MX - 150, 6, "工事会社の集客に強い理由｜営業資料", size=9.5, bold=True, color=G2, align="r")
line(s, MX, 25, W - MX, 25, BLK, 1.2)

rect(s, MX, 62, 188, 9.5, fill=YEL)
text(s, MX, 31, 270, 16, "ホームページを作るだけでは、", size=34, bold=True, color=BLK, ls=1.0)
text(s, MX, 44, 270, 30, "仕事は増えない。", size=66, bold=True, color=BLK, ls=1.0)
text(s, MX, 84, 175, 16,
     ["親方ドットコムは、工事会社のサービス内容・商圏・顧客層に合わせて、",
      "広告、LP、問い合わせ導線を一貫して設計します。"], size=12.5, bold=True, color=G1, ls=1.45)
line(s, 205, 84, 205, 100, BLK, 1.2)
text(s, 210, 84, 73, 16, ["LP制作は、集客に必要な", "6つの工程のうちの1つです。"], size=11, bold=True, color=BLK, ls=1.45)

# lanes
X0 = 56; CW = 33; GAP = 5.8
cols = [X0 + i * (CW + GAP) for i in range(6)]
LA_Y = 116
text(s, MX, LA_Y - 1, 40, 18, ["一般的な", "ホームページ制作"], size=10.5, bold=True, color=G2, ls=1.3)
for i, lab in enumerate(["制作", "公開", "納品"]):
    rect(s, cols[i], LA_Y, CW, 14, fill=LG)
    text(s, cols[i], LA_Y, CW, 14, lab, size=12, bold=True, color=G1, align="c", anchor="m")
    if i < 2: line(s, cols[i] + CW + 0.8, LA_Y + 7, cols[i + 1] - 0.8, LA_Y + 7, G3, 1.2, arrow=True)
sx = cols[2] + CW + 3
rect(s, sx, LA_Y - 2, 1.6, 18, fill=BLK)
line(s, sx + 4, LA_Y + 7, W - MX, LA_Y + 7, G3, 1, dash=True)
text(s, sx + 6, LA_Y + 1, 120, 12, ["納品で完了。公開後の反響づくりは", "含まれないことが多い。"], size=9.5, color=G2, ls=1.35)

LB_Y = 142
text(s, MX, LB_Y, 40, 8, "親方ドットコム", size=13, bold=True, color=BLK)
text(s, MX, LB_Y + 8, 38, 16, ["集客の設計から", "改善まで一貫"], size=9.5, color=G2, ls=1.35)
steps = [("市場分析", ["地域・工事内容・", "競合・検索需要"]),
         ("集客設計", ["訴求・価格提示・", "問い合わせ導線"]),
         ("LP制作", ["悩みと不安を", "解消する構成"]),
         ("広告配信", ["需要のある地域・", "顧客層へ配信"]),
         ("反響分析", ["表示・クリック・", "問い合わせを計測"]),
         ("改善", ["止まっている箇所を", "特定して修正"])]
for i, (lab, desc) in enumerate(steps):
    last = i == 5
    rect(s, cols[i], LB_Y, CW, 30, fill=YEL if last else BLK)
    text(s, cols[i] + 3, LB_Y + 2.2, 10, 8, "%d" % (i + 1), size=15, bold=True, color=BLK if last else YEL, font=NUM, ls=1.0)
    text(s, cols[i] + 3, LB_Y + 9.5, CW - 4, 8, lab, size=13.5, bold=True, color=BLK if last else WHT, ls=1.0)
    text(s, cols[i] + 3, LB_Y + 18, CW - 3, 11, desc, size=8.5, color=BLK if last else "E6E6E6", ls=1.3)
    if i < 5: line(s, cols[i] + CW + 0.8, LB_Y + 15, cols[i + 1] - 0.8, LB_Y + 15, BLK, 1.4, arrow=True)
# loop
cx6 = cols[5] + CW / 2; cx1 = cols[0] + CW / 2; ly = LB_Y + 38
line(s, cx6, LB_Y + 30, cx6, ly, BLK, 1.4)
line(s, cx6, ly, cx1, ly, BLK, 1.4)
line(s, cx1, ly, cx1, LB_Y + 30.6, BLK, 1.4, arrow=True)
rect(s, 118, ly - 3.2, 90, 6.4, fill=WHT)
text(s, 118, ly - 3.2, 90, 6.4, "改善の結果を、次の分析・設計へ戻す", size=10, bold=True, color=BLK, align="c", anchor="m", ls=1.0)
text(s, MX, 199, 140, 5, "親方ドットコム｜工事会社の集客力 根拠資料", size=8, color=G2)
text(s, W - MX - 40, 199, 40, 5, [[("1", {"font": NUM, "size": 11, "bold": True, "color": BLK}),
                                   (" / %d" % TOTAL, {"font": NUM, "size": 9, "color": G2})]], align="r")

# =============================================================== P2
s = prs.slides.add_slide(BLANK)
header(s, 2, TOTAL, "なぜ反響を獲得できるのか")
rect(s, MX, 40.5, 22, 2.2, fill=YEL)
text(s, MX, 27, 200, 16, "反響が出る理由は、4つの施策がつながっていること。", size=22, bold=True, color=BLK, ls=1.0)
text(s, MX, 49, 255, 10, "見込み客が「探す→広告を見る→LPを見る→問い合わせる」と進む各地点で、止まる原因を先に潰します。",
     size=10.5, color=G1, ls=1.4)

# left journey diagram
lx = 24
text(s, MX, 63, 80, 5, "見込み客の動きと、施策が効く場所", size=9, bold=True, color=G2)
nodes = [("見込み客が探す", "地域 × 工事内容で検索"),
         ("広告を見る", "興味を持ってクリック"),
         ("LPを見る", "内容を読んで判断する"),
         ("問い合わせる", "電話・LINE・フォーム")]
ny = [80, 110, 140, 170]
line(s, lx, ny[0] + 3, lx, ny[3] + 3, BLK, 2.2)
for (t1, t2), y in zip(nodes, ny):
    rect(s, lx - 3, y, 6, 6, fill=BLK)
    text(s, lx + 8, y - 1.5, 70, 7, t1, size=13, bold=True, color=BLK, ls=1.0)
    text(s, lx + 8, y + 5.5, 70, 5, t2, size=9, color=G2, ls=1.0)
marker(s, 60, ny[0] + 11, 1)
text(s, 67, ny[0] + 11.6, 30, 5, "配信先を決める", size=8.5, bold=True, color=BLK, ls=1.0)
marker(s, 60, ny[1] + 13.5, 3)
text(s, 67, ny[1] + 14.1, 32, 5, "約束を一致させる", size=8.5, bold=True, color=BLK, ls=1.0)
marker(s, 60, ny[2] + 11, 2)
text(s, 67, ny[2] + 11.6, 32, 5, "不安を解消する", size=8.5, bold=True, color=BLK, ls=1.0)
# feedback loop
fx = 100; ybot = ny[3] + 14; ytop = ny[0] - 5
line(s, lx, ny[3] + 6, lx, ybot, BLK, 1.4)
line(s, lx, ybot, fx, ybot, BLK, 1.4)
line(s, fx, ybot, fx, ytop, BLK, 1.4)
line(s, fx, ytop, lx, ytop, BLK, 1.4)
line(s, lx, ytop, lx, ny[0] - 0.8, BLK, 1.4, arrow=True)
marker(s, 32, ybot + 2.6, 4, fill=BLK, fg=YEL)
text(s, 39, ybot + 3.2, 50, 5, "計測して設計に戻す", size=8.5, bold=True, color=BLK, ls=1.0)

# right: 4 rows
rx = 114; rw = W - MX - rx
rows = [
    ("01", "市場・検索需要の分析",
     ["地域・工事内容・競合・検索キーワードを", "分析し、見込み客が実在する市場と", "配信エリアを決める。"],
     ["需要のない市場に広告費を使わない。", "同じ予算で、見込み客に届く割合を上げる。"]),
    ("02", "反響獲得型LP",
     ["悩み・価格・施工品質への不安を、", "解消する順に構成。実写・代表者・価格・", "無料相談の導線を載せる。"],
     ["不安が残ったまま閉じられるのを防ぐ。", "閲覧を問い合わせに変える。"]),
    ("03", "広告とLPの一体設計",
     ["広告で伝えた内容（工事の種類・価格・", "無料相談）を、LPの最初の画面に", "同じ言葉で載せる。"],
     ["「話が違う」による離脱を抑える。", "クリックを問い合わせまで運ぶ。"]),
]
ry = 62; rh = 30; pitch = 31
for i, (no, ttl, act, eff) in enumerate(rows):
    y = ry + i * pitch
    line(s, rx, y, W - MX, y, BLK, 1.2 if i == 0 else 0.5)
    text(s, rx, y + 3, 20, 14, no, size=30, bold=True, color=BLK, font=NUM, ls=1.0)
    rect(s, rx, y + 15.5, 9, 1.6, fill=YEL)
    text(s, rx + 22, y + 3, 100, 8, ttl, size=14, bold=True, color=BLK, ls=1.0)
    text(s, rx + 22, y + 11, 74, 19, act, size=9, color=G1, ls=1.4)
    text(s, rx + 100, y + 4, 40, 4, "反響への効き方", size=8, bold=True, color=G2, ls=1.0)
    text(s, rx + 100, y + 11, rw - 100, 17, [[(eff[0], {"bold": True, "color": BLK})], eff[1]], size=9.5, color=G1, ls=1.45)
y = ry + 3 * pitch
rect(s, rx, y, rw, 38, fill=BLK)
text(s, rx + 4, y + 3, 20, 14, "04", size=30, bold=True, color=YEL, font=NUM, ls=1.0)
rect(s, rx + 4, y + 15.5, 9, 1.6, fill=YEL)
text(s, rx + 26, y + 3, 100, 8, "データに基づく改善", size=14, bold=True, color=WHT, ls=1.0)
text(s, rx + 26, y + 11, 70, 24,
     ["広告の表示・クリック、LPの閲覧、", "問い合わせを計測する。", "成果を妨げている箇所を特定して直す。",
      "広告ごとにUTM・識別子を付け、", "問い合わせ元の広告まで追える。"], size=9, color="EDEDED", ls=1.35)
text(s, rx + 100, y + 4, 40, 4, "反響への効き方", size=8, bold=True, color=YEL, ls=1.0)
text(s, rx + 100, y + 11, rw - 102, 22,
     [[("感覚ではなく数字で、直す場所を決める。", {"bold": True, "color": WHT})],
      [("直した結果を次の設計に戻し、伸ばし続ける。", {"color": "EDEDED"})]], size=9.5, ls=1.45)

# =============================================================== P3 塗和
s = prs.slides.add_slide(BLANK)
header(s, 3, TOTAL, "制作事例 01")
rect(s, MX, 39.5, 14, 3.4, fill=YEL)
text(s, MX, 25, 40, 18, "塗和", size=36, bold=True, color=BLK, ls=1.0)
text(s, 50, 31.5, 120, 7, "埼玉県三郷市｜外壁塗装・屋根工事・雨漏り修理", size=11.5, bold=True, color=G1, ls=1.0)
text(s, 50, 38, 230, 6, "地元の職人の直接施工を、顔・実写・価格・相談導線で最初の1画面に収めたLP", size=9.5, color=G2, ls=1.0)

PX, PY, PW = MX, 48, 118
pic(s, "towa_pc_fv.jpg", PX, PY, w=PW)
ph = PW * 900 / 1440
line(s, PX, PY, PX + PW, PY, LN, 0.5)
SPX = PX + PW + 4; SPW = 38
pic(s, "towa_sp_fv.jpg", SPX, PY, w=SPW)
sph = SPW * 1688 / 780
text(s, PX, PY + ph + 1.5, PW, 4, "PC（1440px）", size=8, color=G2, ls=1.0)
text(s, SPX, PY + sph + 1.5, SPW, 4, "SP（390px）", size=8, color=G2, ls=1.0)
# band & voice crops
by = PY + ph + 7
bh = PW * 294 / 1440
pic(s, "towa_band.jpg", PX, by, w=PW, h=bh)
vy = by + bh + 3
vh = PW * 400 / 1120
pic(s, "towa_voice.jpg", PX, vy, w=PW, h=vh)
# markers (positions as ratios inside images)
marker(s, PX + PW * 0.50 - 2.7, PY + ph * 0.40, 1)        # character
marker(s, PX + PW * 0.80, PY + ph * 0.20, 2)              # photos
marker(s, PX + PW * 0.30, PY + ph * 0.72, 3)              # price
marker(s, PX + PW * 0.87, PY + ph * 0.78, 4)              # CTA
marker(s, PX + 2, by + 2, 5)
marker(s, PX + PW * 0.585, vy + 2, 6)
# SP marker for phone button
marker(s, SPX + 2, PY + sph * 0.78, 4)

# right text
tx = 186; tw = W - MX - tx
y = 27
def block(label, body, y, h, size=9.2):
    line(s, tx, y, W - MX, y, BLK, 0.5)
    text(s, tx, y + 2, tw, 4, label, size=8.5, bold=True, color=G2, ls=1.0)
    text(s, tx, y + 7, tw, h, body, size=size, color=G1, ls=1.4)

block("事業内容", "埼玉県三郷市の塗装専門店。外壁塗装・屋根工事・雨漏り修理・部分補修。", 27, 10)
block("集客上の課題（設計時の前提）",
      "塗装は価格が見えにくく、業者の良し悪しも判断しにくい。「中間業者が入るのでは」「小さな補修を頼んでよいのか」という迷いで、相談の手前で止まりやすい。",
      46, 22)
block("LPの設計意図",
      "比較サイトや大手に埋もれないよう、「地元の職人が直接施工」を顔と実写で示し、価格と相談のハードルを最初の画面で下げる。",
      70, 18)
yy = 90
line(s, tx, yy, W - MX, yy, BLK, 1.2)
text(s, tx, yy + 2, tw, 4, "反響獲得のための工夫", size=8.5, bold=True, color=BLK, ls=1.0)
tips = [
    ("代表の似顔絵キャラクター", "独自素材。顔の見える会社として記憶に残す。"),
    ("実際の施工・住宅写真", "斜めカットで構成。汎用素材に見せない。"),
    ("価格を2段で提示", "部分補修9,800円〜、現地調査・見積り0円。"),
    ("電話とフォームを最初の画面に", "8:00〜18:00年中無休。入力は約1分。"),
    ("資格と経験を数字で", "1級塗装技能士・300件以上・直接施工。"),
    ("お客様アンケートの原文", "施工事例とセットで第三者の声を見せる。"),
]
ty = yy + 9
for i, (a, b) in enumerate(tips):
    yi = ty + i * 13.6
    marker(s, tx, yi + 0.3, i + 1, d=4.6)
    text(s, tx + 6.5, yi, tw - 6.5, 5, a, size=9.2, bold=True, color=BLK, ls=1.0)
    text(s, tx + 6.5, yi + 5, tw - 6.5, 8, b, size=8.6, color=G1, ls=1.3)
text(s, tx, 187, tw, 8, ["計測：電話クリックとフォーム送信を、", "GTM/GA4のイベントで計測する設計。"],
     size=8, color=G2, ls=1.3)

# =============================================================== P4 匠美
s = prs.slides.add_slide(BLANK)
header(s, 4, TOTAL, "制作事例 02")
rect(s, MX, 39.5, 28, 3.4, fill=YEL)
text(s, MX, 25, 60, 18, "匠美塗装", size=36, bold=True, color=BLK, ls=1.0)
text(s, 78, 31.5, 150, 7, "外壁塗装・屋根修理・雨漏り修理｜静岡県西部", size=11.5, bold=True, color=G1, ls=1.0)
text(s, 78, 38, 190, 6, "同じ設計の考え方でも、業種と職人の個性に合わせて、世界観まで作り分ける", size=9.5, color=G2, ls=1.0)

PW2 = 132; PX2 = MX; PY2 = 50
pic(s, "taku_pc_fv.jpg", PX2, PY2, w=PW2)
ph2 = PW2 * 900 / 1440
SPX2 = PX2 + PW2 + 5; SPW2 = 40
pic(s, "taku_sp_fv.jpg", SPX2, PY2, w=SPW2)
sph2 = SPW2 * 1688 / 780
text(s, PX2, PY2 + ph2 + 1.5, 60, 4, "PC（1440px）", size=8, color=G2, ls=1.0)
text(s, SPX2, PY2 + sph2 + 1.5, 60, 4, "SP（390px）", size=8, color=G2, ls=1.0)
marker(s, PX2 + PW2 * 0.07, PY2 + ph2 * 0.30, 1)
marker(s, PX2 + PW2 * 0.62, PY2 + ph2 * 0.58, 2)
marker(s, PX2 + PW2 * 0.036, PY2 + ph2 * 0.635, 3)
marker(s, PX2 + PW2 * 0.84, PY2 + ph2 * 0.06, 4, fill=YEL)
marker(s, SPX2 + 2, PY2 + sph2 * 0.88, 4)

tx2 = SPX2 + SPW2 + 8; tw2 = W - MX - tx2
def block2(label, body, y, h, size=9.2):
    line(s, tx2, y, W - MX, y, BLK, 0.5)
    text(s, tx2, y + 2, tw2, 4, label, size=8.5, bold=True, color=G2, ls=1.0)
    text(s, tx2, y + 7, tw2, h, body, size=size, color=G1, ls=1.4)
block2("事業内容", "外壁塗装・屋根修理・雨漏り修理を行う塗装会社。", 50, 8)
block2("集客上の課題（設計時の前提）", "塗装は価格競争になりやすく、腕の差が写真と文章だけでは伝わりにくい。", 65, 14)
block2("LPの設計意図", "技能と覚悟を最初に見せ、「この人に頼みたい」を価格の前につくる。", 87, 14)
line(s, tx2, 109, W - MX, 109, BLK, 1.2)
text(s, tx2, 111, tw2, 4, "反響獲得のための工夫", size=8.5, bold=True, color=BLK, ls=1.0)
tips2 = [
    ("筆文字と職人の写真", "屋号を大きく、モノクロの本人写真で記憶に残す。"),
    ("「一級塗装技能士」の縦書き", "資格を、読み流されない位置で見せる。"),
    ("保証・実績・対応工事を1列に", "最初の画面で判断材料をそろえる。"),
    ("LINEの写真相談", "症状を写真1枚で送るだけ。電話も常時表示。"),
]
for i, (a, b) in enumerate(tips2):
    yi = 119 + i * 14
    marker(s, tx2, yi + 0.3, i + 1, d=4.6)
    text(s, tx2 + 6.5, yi, tw2 - 6.5, 5, a, size=9.2, bold=True, color=BLK, ls=1.0)
    text(s, tx2 + 6.5, yi + 5, tw2 - 6.5, 9, b, size=8.6, color=G1, ls=1.3)

# bottom-left: principle comparison
by = 147
line(s, MX, by, 185, by, BLK, 1.2)
text(s, MX, by + 3, 120, 6, "企業ごとに、見せ方を作り分ける", size=13, bold=True, color=BLK, ls=1.0)
cmp_rows = [
    ("", "塗和", "匠美塗装"),
    ("世界観", "白×濃紺×黄色。明るく、分かりやすく", "黒×金。職人の技と覚悟を前面に"),
    ("顔になる素材", "代表の似顔絵と施工写真", "筆文字の屋号とモノクロの職人写真"),
    ("先に下げる不安", "価格と相談への不安（9,800円〜・0円）", "技術への不安（資格・保証・実績）"),
    ("主な導線", "電話・フォーム", "LINE写真相談・電話"),
]
cx = [MX, MX + 27, MX + 27 + 73]; cwid = [26, 72, 72]
for i, r in enumerate(cmp_rows):
    yy = by + 12 + i * 7.4
    if i == 0:
        for j in (1, 2): text(s, cx[j], yy, cwid[j], 5, r[j], size=9.5, bold=True, color=BLK, ls=1.0)
        rect(s, cx[1], yy + 5, 8, 1.3, fill=YEL); rect(s, cx[2], yy + 5, 8, 1.3, fill=YEL)
        continue
    line(s, MX, yy - 1.3, 185, yy - 1.3, LN, 0.5)
    text(s, cx[0], yy, cwid[0], 5, r[0], size=8.4, bold=True, color=G2, ls=1.0)
    text(s, cx[1], yy, cwid[1], 5, r[1], size=8.6, color=G1, ls=1.0)
    text(s, cx[2], yy, cwid[2], 5, r[2], size=8.6, color=G1, ls=1.0)

# =============================================================== P5 data (自社Meta実績 / 実配信クリエイティブ / 塗和は制作事例)
import sys, glob; sys.path.insert(0, HERE)
from meta_data import agg
T = agg()
yen = lambda v: "¥{:,.0f}".format(v)
# --- Metaの「結果」に設定されたコンバージョンイベント。未特定のため中立の名称。特定できたらここだけ書き換える
RESULT_LABEL = "広告経由の成果"
RESULT_DEF = "Meta広告に設定したコンバージョン"
s = prs.slides.add_slide(BLANK)
header(s, 5, TOTAL, "集客力を裏付けるデータ")
rect(s, MX, 40.5, 22, 2.2, fill=YEL)
text(s, MX, 27, 270, 16, "工事業界に特化した、広告運用と反響獲得の設計。", size=22, bold=True, color=BLK, ls=1.0)

# ---- left: 自社実績 big numbers
rect(s, MX, 49, 38, 6, fill=BLK)
text(s, MX, 49, 38, 6, "自社の広告実績", size=9.5, bold=True, color=WHT, align="c", anchor="m", ls=1.0)
text(s, MX + 41, 50, 100, 5, "親方ドットコムLP／Meta広告／2026/9/4〜11/12（%d日間）" % T["days"], size=8.8, color=G1, ls=1.0)
text(s, MX, 62, 70, 5, RESULT_LABEL, size=9.5, bold=True, color=BLK)
text(s, MX - 1, 65, 70, 40, str(T["res"]), size=112, bold=True, color=BLK, font=NUM, ls=0.85)
text(s, MX + 52, 92, 20, 10, "件", size=26, bold=True, color=BLK, ls=1.0)
rect(s, MX, 107.5, 66, 2, fill=YEL)
x2 = 88
text(s, x2, 62, 60, 5, "成果1件あたりの広告費", size=9.5, bold=True, color=BLK)
text(s, x2 - 0.5, 68, 60, 24, yen(T["cpa"]), size=60, bold=True, color=BLK, font=NUM, ls=0.9)
text(s, x2, 91, 60, 5, "広告費", size=9.5, bold=True, color=BLK)
text(s, x2 - 0.5, 96, 60, 14, yen(T["spend"]), size=32, bold=True, color=BLK, font=NUM, ls=0.9)

# ---- funnel (簡易): 見られた数 / 届いた成果
fy = 120
line(s, MX, fy, 165, fy, BLK, 1.2)
text(s, MX, fy + 2.5, 120, 6, "見られた数と、届いた成果は別の数字", size=11, bold=True, color=BLK, ls=1.0)
cols4 = [("広告の表示回数", "{:,}".format(T["imp"]), False), ("クリック", "{:,}".format(T["clk"]), False),
         ("LPの閲覧", "{:,}".format(T["lpv"]), False), (RESULT_LABEL, str(T["res"]), True)]
cw4 = [41, 33, 33, 40]; xx = MX; cx4 = []
for w_ in cw4: cx4.append(xx); xx += w_
for i, (lab, num, strong) in enumerate(cols4):
    text(s, cx4[i], fy + 13, cw4[i] - 2, 4, lab, size=8.5, bold=True, color=BLK if strong else G2, ls=1.0)
    text(s, cx4[i], fy + 18, cw4[i] - 1, 13, num, size=29, bold=True, color=BLK if strong else G3, font=NUM, ls=0.9)
    if strong: rect(s, cx4[i], fy + 33, 8, 1.4, fill=YEL)
sepx = cx4[3] - 3
line(s, sepx, fy + 12, sepx, fy + 36, BLK, 1.4)
text(s, cx4[0], fy + 37, 100, 4, "問い合わせではありません", size=8, color=G2, ls=1.0)

# ---- definitions
dy = 164
line(s, MX, dy, 165, dy, LN, 0.5)
defs = [
    "集計期間：2026/9/4〜11/12（70日間）｜対象：親方ドットコムLPのMeta広告｜出典：営業台帳（日次広告実績）",
    "成果の定義：%s。表示・クリック・LP閲覧は含まない" % RESULT_DEF,
    "CPA（成果1件あたりの広告費）＝広告費÷成果。商談・成約は含まない",
]
text(s, MX, dy + 2.5, 151, 26, defs, size=8, color=G1, ls=1.35, space=2.5)

# ---- right top: 実配信クリエイティブ
rx = 178; rw = W - MX - rx
text(s, rx, 49.5, rw, 5, "実際に配信した広告", size=10.5, bold=True, color=BLK)
rect(s, rx, 56, 10, 1.4, fill=YEL)
cr = sorted(glob.glob(os.path.join(A, "ad_creative_*.*")))[:3]
CH = 44
if cr:
    from PIL import Image as _I
    cxp = rx
    for f in cr:
        iw, ih = _I.open(f).size; w_ = CH * iw / ih
        s.shapes.add_picture(f, Mm(cxp), Mm(60), height=Mm(CH)); cxp += w_ + 3
else:
    for i in range(3):
        sh = rect(s, rx + i * 35, 60, 32, CH, fill=None, line=G3, lw=0.75)
        sh.line.dash_style = 4
        text(s, rx + i * 35, 60, 32, CH, ["広告画像", "差し込み位置"], size=8.5, color=G2, align="c", anchor="m", ls=1.4)

# ---- right bottom: 支援先の制作事例(塗和) — 自社実績と区別
py0 = 112
rect(s, rx, py0, rw, 82, fill=PAPER)
rect(s, rx, py0, 3, 82, fill=YEL)
text(s, rx + 7, py0 + 3, rw - 10, 5, "支援先の制作事例｜塗和（外壁塗装）", size=10, bold=True, color=BLK)
pw = 56; sw = 22
pic(s, "towa_pc_fv.jpg", rx + 7, py0 + 11, w=pw)
pic(s, "towa_sp_fv.jpg", rx + 7 + pw + 3, py0 + 11, w=sw)
text(s, rx + 7, py0 + 11 + sw * 1688 / 780 + 2, rw - 12, 5, "広告→LP→電話・フォーム相談の集客モデル", size=8.4, bold=True, color=G1, ls=1.0)
rect(s, rx + 7, py0 + 66, rw - 12, 12.5, fill=YEL)
text(s, rx + 9.5, py0 + 67.2, rw - 16, 11, ["左の数値は、親方ドットコム自社の広告実績です。", "塗和は制作事例で、塗和の獲得実績ではありません。"], size=8.2, bold=True, color=BLK, ls=1.4)

# =============================================================== P6 体制
s = prs.slides.add_slide(BLANK)
header(s, 6, TOTAL, "継続的に改善できる体制")
rect(s, MX, 40.5, 22, 2.2, fill=YEL)
text(s, MX, 27, 220, 16, "制作して終わりにせず、改善を続ける。", size=22, bold=True, color=BLK, ls=1.0)
text(s, MX, 49, 150, 12, ["集客の課題は、LP・広告・計測・問い合わせ後のどこかにあります。", "6つの機能を一つのチームで回し、課題に応じて直し続けます。"],
     size=10.5, color=G1, ls=1.4)

fn = [
    ("マーケティング設計", "商圏・サービス・顧客層から、訴求と配信エリアを決める"),
    ("広告クリエイティブ制作", "バナー・画像・コピーを制作。広告ごとに識別子を付ける"),
    ("LP制作・改善", "反響獲得型のLP。実写・価格・無料相談の導線を設計し直し続ける"),
    ("広告運用", "Meta広告・Google広告の配信と、日次の数値確認"),
    ("アクセス解析", "GTM/GA4で、電話・LINE・フォームの各クリックと送信を計測"),
    ("問い合わせ以降の成果確認", "LINE・フォームの問い合わせを台帳に集約し、広告別に追う"),
]
fy = 66
for i, (a, b) in enumerate(fn):
    y = fy + i * 21
    line(s, MX, y, 160, y, BLK, 1.2 if i == 0 else 0.5)
    text(s, MX, y + 3, 14, 12, "%d" % (i + 1), size=24, bold=True, color=BLK, font=NUM, ls=1.0)
    rect(s, MX, y + 14.2, 6, 1.4, fill=YEL)
    text(s, MX + 15, y + 3.5, 130, 7, a, size=13, bold=True, color=BLK, ls=1.0)
    text(s, MX + 15, y + 11, 130, 8, b, size=9.5, color=G1, ls=1.35)
line(s, MX, fy + 6 * 21, 160, fy + 6 * 21, BLK, 0.5)

# right: improvement log (black)
rx = 172
rect(s, rx, 27, W - MX - rx, 164, fill=BLK)
text(s, rx + 7, 32, 100, 5, "実際の改善履歴", size=14, bold=True, color=WHT, ls=1.0)
text(s, rx + 7, 39.5, 100, 8, "親方ドットコム自社LP｜2026年9〜10月", size=9, color="E0E0E0", ls=1.0)
log = [
    ("9/2", "Googleタグマネージャーを導入"),
    ("9/3", "LINEボタンのクリック計測を全8箇所に追加"),
    ("9/4", "LINEのヒアリング回答を営業台帳へ自動記録"),
    ("9/11", ["フォームにUTMを追加。LINE登録にも", "広告クリエイティブを紐付け"]),
    ("9/18", "CTAの文言を「無料診断」に統一"),
    ("9/20", ["FVの訴求を「直請け」に変更し、", "サイト全体の表記も統一"]),
    ("10/15", "PC表示の文字サイズ・余白を拡大し、読みやすさを改善"),
    ("10/18", "仕組みの説明セクションを全面リニューアル"),
    ("10/23", "Meta広告の日次計測に新キャンペーンを追加"),
]
lx = rx + 6; ly0 = 52
line(s, lx + 15.5, ly0 + 1, lx + 15.5, ly0 + 9 * 14.2 - 6, "6A6A6A", 1)
for i, (d, t) in enumerate(log):
    yy = ly0 + i * 14.2
    text(s, lx, yy, 12, 6, d, size=11, bold=True, color=YEL, font=NUM, align="r", ls=1.0)
    rect(s, lx + 14, yy + 1.6, 3, 3, fill=YEL)
    text(s, lx + 20, yy, W - MX - lx - 22, 12, t, size=9, color=WHT, ls=1.35)
text(s, rx + 7, 181, W - MX - rx - 14, 9,
     "出典：自社LPの更新履歴（2026年9〜10月）。件数への効果は、期間が短いため数値比較を行っていません。",
     size=7.8, color="D0D0D0", ls=1.3)
text(s, MX, 196 - 12, 150, 5, "", size=8)

prs.save(OUT)
print("saved", OUT)
