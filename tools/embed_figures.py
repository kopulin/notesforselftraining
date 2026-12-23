"""抽圖並嵌入譯文：把 Markdown 內的單行佔位

    [[FIG 1-1|步兵排|Infantry rifle platoon]]

換成 <figure> 區塊，並從原始 PDF 以 200 dpi 渲染該圖。
用法：python3 tools/embed_figures.py <PDF> <手冊代號> docs/<手冊代號>/*.md

比對方式與 extract_figures.py 相同（行首為「Figure X-Y.」的圖說，取其正上方的圖片）；
圖片被切成多塊或以向量繪製時，會合併圖說上方所有相連的圖片與繪圖範圍。
"""
import os
import re
import sys

import pymupdf

PH = re.compile(r'^\[\[FIG ([0-9A-E]+-\d+)\|(.+?)\|(.+?)\]\]$', re.M)
CAP = re.compile(r'^Figure\s+([0-9A-E]+-\d+)\.\s')


def captions(doc):
    """圖號 -> [(頁索引, 圖說 bbox)]，略過書前目錄（圖說後有點線）。"""
    found = {}
    for pno, page in enumerate(doc):
        for b in page.get_text('dict')['blocks']:
            for line in b.get('lines', []):
                text = ''.join(s['text'] for s in line['spans']).strip()
                m = CAP.match(text)
                if m and '....' not in text and pno > 21:
                    found.setdefault(m.group(1), []).append((pno, pymupdf.Rect(line['bbox'])))
    return found


def figure_rect(page, cap):
    rects = [pymupdf.Rect(i['bbox']) for i in page.get_image_info()]
    rects += [pymupdf.Rect(d['rect']) for d in page.get_drawings()]
    rects = [r for r in rects if r.y1 <= cap.y0 + 4 and r.y0 > 110 and r.width < 420]
    big = [r for r in rects if r.width > 60 and r.height > 30 and cap.y0 - r.y1 < 60]
    if not big:
        return None
    out = max(big, key=lambda r: (r.y1, r.width * r.height))
    changed = True
    while changed:
        changed = False
        for r in rects:
            grown = out + (-3, -3, 3, 3)
            if grown.intersects(r) and not out.contains(r):
                out = out | r
                changed = True
    return out


def label(page):
    m = re.search(r'^\s*((?:\d+|[A-E])-\d+)\s*$', page.get_text(), re.M)
    return m.group(1) if m else '?'


def main():
    pdf, slug, files = sys.argv[1], sys.argv[2], sys.argv[3:]
    doc = pymupdf.open(pdf)
    caps = captions(doc)
    outdir = f'docs/public/images/{slug}'
    os.makedirs(outdir, exist_ok=True)
    failed = []

    def embed(m):
        fid, zh, en = m.groups()
        for pno, cap in caps.get(fid, []):
            rect = figure_rect(doc[pno], cap)
            if rect:
                break
        else:
            failed.append(fid)
            return m.group(0)
        ch, seq = fid.split('-')
        name = f"fig-{ch.lower() if ch.isalpha() else ch.zfill(2)}-{int(seq):02d}.png"
        doc[pno].get_pixmap(clip=rect, dpi=200).save(f'{outdir}/{name}')
        print(fid, 'p.' + label(doc[pno]), [round(v) for v in rect])
        return (f'<figure>\n  <img src="/images/{slug}/{name}" alt="圖 {fid}．{zh}" />\n'
                f'  <figcaption>圖 {fid}．{zh}（原書 p.{label(doc[pno])}）<br />'
                f'原文圖說：Figure {fid}. {en}</figcaption>\n</figure>')

    for f in files:
        with open(f, encoding='utf-8') as fh:
            s = fh.read()
        new = PH.sub(embed, s)
        if new != s:
            with open(f, 'w', encoding='utf-8') as fh:
                fh.write(new)
    if failed:
        sys.exit(f'找不到圖：{failed}')


if __name__ == '__main__':
    main()
