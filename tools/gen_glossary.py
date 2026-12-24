#!/usr/bin/env python3
"""術語表產生器

從 docs/<手冊>/ 各章的「章末術語對照表」與書末縮寫詞彙表彙整出：
  1) docs/.vitepress/glossary.json                ── 網站術語表頁面（/glossary）的資料
  2) 術語總表_zh-TW.md                            ── 跨手冊總表
  3) TC_3-21.76/TC_3-21.76_全書術語總表_zh-TW.md  ── 遊騎兵手冊單冊版

原則：**章末術語表為主檔、以上三份為產生結果**。改譯名請改章末表，再執行本程式。
`npm run docs:build`／`docs:dev` 會自動先執行，網站不會用到過期的資料。
新增手冊：在 MANUALS 加一行。資料夾還不存在的手冊會略過。

用法：python3 tools/gen_glossary.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'

# (文件編號, 書名, docs/ 下的資料夾)
MANUALS = [
    ('TC 3-21.76', '遊騎兵手冊', 'ranger-handbook'),
    ('TC 3-25.26', '地圖判讀與地面導航', 'tc-3-25.26'),
    ('ATP 4-02.11', '傷患處置', 'atp-4-02.11'),
]

KEEP = '（保留原文）'

# 同一個詞在不同語境有不同意思，需要人工說明的項目
AMBIGUOUS = [
    ('TQ', 'TC 3-21.76 Ch11', '戰術詢問（tactical questioning）', 'TC 3-21.76 詞彙表只收錄此義'),
    ('TQ', 'TC 3-21.76 Ch15、ATP 4-02.11', '止血帶（tourniquet）', '兩份文件的醫療章節同此用法'),
    ('TQ', 'TC 3-21.76 附錄 A', '戰術詢問員（tactical questioner）', '執行戰術詢問的人員'),
    ('cloverleaf', 'TC 3-21.76 Ch7', '四葉草環繞法', '偵察技巧（使用者指定譯名）'),
    ('cloverleaf', 'TC 3-21.76 Ch13', '苜蓿葉型交流道', '道路工程用語，與上者無關'),
    ('high carry／low carry', 'TC 3-21.76 Ch11／Ch12', '高姿／低姿持槍／搬運', '前者為持槍姿勢，後者為小艇搬運'),
    ('slough／dead water', 'TC 3-21.76 Ch12', '盲汊／靜水區', '前者為盲端支汊，後者為主河道上的無流段'),
    ('SE', 'TC 3-21.76 Ch7、附錄 A／詞彙表', '敏感地點蒐證／地點蒐證', '正文與原文詞彙表全稱不一致'),
    ('CLS／CMC', 'TC 3-21.76、ATP 4-02.11', '戰鬥救護員／醫務兵', 'CLS 階層低於 CMC（combat medic）'),
]


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def tables(text):
    """逐一回傳 (表頭, 資料列)"""
    for m in re.finditer(r'^(\|.+\|)[ \t]*\n\|[-| :]+\|[ \t]*\n((?:\|.*(?:\n|$))*)', text, re.M):
        yield cells(m[1]), [cells(l) for l in m[2].splitlines()]


def plain(s):
    """去掉 Markdown 跳脫字元（網頁不經 Markdown 處理）；**粗體** 由網頁元件處理"""
    return re.sub(r'\\([^\w\s])', r'\1', s)


def norm(s):
    return re.sub(r'[\s\-‐–]+', ' ', s).strip().casefold()


def chapter_label(slug):
    if slug == 'glossary':
        return '詞彙表'
    if slug.startswith('app-'):
        return '附錄 ' + slug[4].upper()
    n = int(slug[:2])
    return f'Ch{n}' if n else '前言'


def read_manual(folder):
    """回傳一本手冊的 [(原文, 譯文, 說明, slug)]，書末詞彙表排最後"""
    rows = []
    for f in sorted(folder.glob('*.md')):
        if f.stem in ('index', 'glossary'):
            continue
        text = f.read_text(encoding='utf-8')
        m = re.search(r'^## .*術語對照表?[ \t]*$', text, re.M)
        if not m:
            continue
        for head, body in tables(text[m.end():]):
            if not head[0].startswith(('原文', '英文')):
                continue
            for r in body:
                if len(r) >= 2 and r[0] and r[1]:
                    rows.append((r[0], r[1], r[2] if len(r) > 2 else '', f.stem))

    # 書末詞彙表：章末表已有同一縮寫、同一全稱時只補出處，不另列一條
    glossary = folder / 'glossary.md'
    if glossary.exists():
        known = [r[0] for r in rows]
        for head, body in tables(glossary.read_text(encoding='utf-8')):
            if head[:3] != ['縮寫', '英文全稱', '中文']:
                continue
            for abbr, full, zh in (r[:3] for r in body):
                word = re.compile(r'(?<![A-Za-z0-9])' + re.escape(abbr) + r'(?![A-Za-z0-9])')
                same = next((k for k in known if k == abbr
                             or (word.search(k) and norm(full) in norm(k))), None)
                if same:
                    rows.append((same, '', '', 'glossary'))
                else:
                    rows.append((f'{abbr} ({full})', zh, '', 'glossary'))
    return rows


def collect(manuals):
    """合併同一原文（不分大小寫）。每條記錄各譯文及其出處。"""
    data = {}
    for mi, (_, _, folder) in enumerate(manuals):
        for en, zh, note, slug in read_manual(DOCS / folder):
            e = data.setdefault(norm(en), {'en': en, 'senses': []})
            senses = e['senses']
            if not zh:        # 書末詞彙表只補出處：併到同一本手冊最先出現的譯文
                s = next(s for s in senses if any(src[0] == mi for src in s['src']))
            else:
                s = next((s for s in senses if s['zh'] == zh), None)
                if s is None:
                    s = {'zh': zh, 'note': '', 'src': []}
                    senses.append(s)
            s['note'] = s['note'] or note
            if [mi, slug] not in s['src']:
                s['src'].append([mi, slug])
    for e in data.values():   # 有正式譯文時，不必再列「（保留原文）」
        real = [s for s in e['senses'] if s['zh'] != KEEP]
        kept = [s for s in e['senses'] if s['zh'] == KEEP]
        if real and kept:
            for s in kept:
                real[0]['src'] += [x for x in s['src'] if x not in real[0]['src']]
                real[0]['note'] = real[0]['note'] or s['note']
            e['senses'] = real
        for s in e['senses']:
            s['src'].sort(key=lambda x: x[0])
    return sorted(data.values(), key=lambda e: sort_key(e['en']))


def sort_key(en):
    s = re.sub(r'^[^0-9A-Za-z]+', '', en)
    return (not s[:1].isalpha(), s.casefold(), en)


def letter(en):
    s = re.sub(r'^[^0-9A-Za-z]+', '', en)
    return s[0].upper() if s[:1].isalpha() else '數字與符號'


def source_text(src, manuals):
    out = []
    for mi, (code, _, _) in enumerate(manuals):
        chs = [chapter_label(slug) for i, slug in src if i == mi]
        if chs:
            out.append((code + ' ' if len(manuals) > 1 else '') + '、'.join(chs))
    return '｜'.join(out)


def write_json(path, entries, manuals):
    chapters = {}
    for e in entries:
        for s in e['senses']:
            for mi, slug in s['src']:
                chapters[slug] = chapter_label(slug)
    data = {
        'manuals': [{'code': c, 'title': t, 'path': f'/{d}/'} for c, t, d in manuals],
        'chapters': dict(sorted(chapters.items())),
        'ambiguous': [dict(zip(('en', 'where', 'zh', 'note'), a)) for a in AMBIGUOUS],
        'entries': [{'letter': letter(e['en']), 'en': plain(e['en']),
                     'senses': [{**s, 'zh': plain(s['zh']), 'note': plain(s['note'])} for s in e['senses']]}
                    for e in entries],
    }
    # 一條一行，diff 才看得出改了哪個詞
    body = ',\n'.join(json.dumps(e, ensure_ascii=False, separators=(',', ':')) for e in data.pop('entries'))
    top = json.dumps(data, ensure_ascii=False, indent=1)
    path.write_text(f'{top[:-2]},\n "entries": [\n{body}\n]\n}}\n', encoding='utf-8')


def write_md(path, title, entries, manuals):
    multi = [e for e in entries if len(e['senses']) > 1]
    L = [f'# {title}', '',
         '> **涵蓋文件**：' + '、'.join(f'{c}《{t}》' for c, t, _ in manuals),
         f'> **條目數**：{len(entries)} 條，由各章的章末術語對照表與書末詞彙表自動彙整。',
         '> **產生方式**：`python3 tools/gen_glossary.py`。請勿直接修改本檔，改譯名請改章末表再重新產生。', '',
         '## 一詞多義與易混淆', '', '| 原文 | 出處 | 譯文 | 說明 |', '|---|---|---|---|']
    L += ['| ' + ' | '.join(a) + ' |' for a in AMBIGUOUS]
    L += ['', f'## 有多種譯法的條目（{len(multi)} 條）', '',
          '同一原文在不同章節的譯文寫法不同。有些是語境不同，有些尚未統一。', '',
          '| 原文 | 譯文與出處 |', '|---|---|']
    L += [f"| {e['en']} | " + '<br>'.join(f"{s['zh']}（{source_text(s['src'], manuals)}）" for s in e['senses']) + ' |'
          for e in multi]
    current = None
    for e in entries:
        if letter(e['en']) != current:
            current = letter(e['en'])
            L += ['', f'## {current}', '', '| 原文 | 譯文 | 說明 | 出處 |', '|---|---|---|---|']
        for s in e['senses']:
            L.append(f"| {e['en']} | {s['zh']} | {s['note']} | {source_text(s['src'], manuals)} |")
    path.write_text('\n'.join(L) + '\n', encoding='utf-8')


def main():
    manuals = [m for m in MANUALS if (DOCS / m[2]).is_dir()]
    entries = collect(manuals)
    write_json(DOCS / '.vitepress/glossary.json', entries, manuals)
    write_md(ROOT / '術語總表_zh-TW.md', '術語總表（跨手冊）', entries, manuals)
    ranger = MANUALS[:1]
    write_md(ROOT / 'TC_3-21.76/TC_3-21.76_全書術語總表_zh-TW.md',
             'TC 3-21.76《遊騎兵手冊》全書術語總表', collect(ranger), ranger)
    print(f'術語表：{len(entries)} 條，涵蓋 ' + '、'.join(m[0] for m in manuals))


if __name__ == '__main__':
    main()
