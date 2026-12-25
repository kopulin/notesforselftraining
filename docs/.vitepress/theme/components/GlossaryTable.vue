<script setup lang="ts">
// 術語表頁面。資料由 tools/gen_glossary.py 從各章末術語對照表產生
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'
import raw from '../../glossary.json'

interface Sense { zh: string; note: string; src: [number, string][] }
interface Entry { letter: string; en: string; senses: Sense[] }
interface Glossary {
  manuals: { code: string; title: string; path: string }[]
  chapters: Record<string, string>
  ambiguous: { en: string; where: string; zh: string; note: string }[]
  entries: Entry[]
}
const { manuals, chapters, ambiguous, entries } = raw as unknown as Glossary

const query = ref('')
const manual = ref(-1)   // -1＝全部手冊

const inManual = (s: Sense, m: number) => m < 0 || s.src.some(([i]) => i === m)
const counts = manuals.map((_, m) => entries.filter(e => e.senses.some(s => inManual(s, m))).length)

const plain = (s: string) => s.replaceAll('**', '').toLowerCase()
const index = new Map(entries.map(e => [
  e, plain([e.en, ...e.senses.flatMap(s => [s.zh, s.note])].join('\n'))
]))

const found = computed(() => {
  const words = plain(query.value).split(/\s+/).filter(Boolean)
  return entries
    .filter(e => words.every(w => index.get(e)!.includes(w)))
    .map(e => ({ ...e, senses: e.senses.filter(s => inManual(s, manual.value)) }))
    .filter(e => e.senses.length)
})

const groups = computed(() => {
  const out: { letter: string; id: string; items: Entry[] }[] = []
  for (const e of found.value) {
    if (out.at(-1)?.letter !== e.letter) {
      out.push({ letter: e.letter, id: /^[A-Z]$/.test(e.letter) ? `letter-${e.letter}` : 'letter-other', items: [] })
    }
    out.at(-1)!.items.push(e)
  }
  return out
})

// 出處依手冊分組，篩選時只留選取的手冊
const sources = (s: Sense) => manuals
  .map((m, i) => ({ ...m, slugs: s.src.filter(([j]) => j === i).map(([, slug]) => slug), i }))
  .filter(m => m.slugs.length && (manual.value < 0 || manual.value === m.i))

// 說明欄的 **粗體**：奇數段為粗體
const bold = (s: string) => s.split('**')

function reset() {
  query.value = ''
  manual.value = -1
}
</script>

<template>
  <div class="Glossary">
    <div class="controls">
      <label class="search-label" for="glossary-search">搜尋術語</label>
      <div class="search-box">
        <span class="ui-icon icon-search" />
        <input
          id="glossary-search" v-model="query" class="search" type="search"
          placeholder="輸入英文、縮寫或中文" autocomplete="off" spellcheck="false"
        />
      </div>
      <div class="filters" role="group" aria-label="依手冊篩選">
        <button type="button" :aria-pressed="manual === -1" @click="manual = -1">
          全部 <span class="count">{{ entries.length }}</span>
        </button>
        <button v-for="(m, i) in manuals" :key="m.code" type="button" :aria-pressed="manual === i" @click="manual = i">
          {{ m.title }} <span class="count">{{ counts[i] }}</span>
        </button>
      </div>
    </div>

    <details class="ambiguous">
      <summary>一詞多義與易混淆的術語（{{ ambiguous.length }} 項）</summary>
      <dl>
        <div v-for="a in ambiguous" :key="a.en + a.where">
          <dt>{{ a.en }}：{{ a.zh }}</dt>
          <dd>{{ a.note }}（{{ a.where }}）</dd>
        </div>
      </dl>
    </details>

    <p class="status" role="status">共 {{ found.length }} 條</p>

    <nav v-if="groups.length > 1" class="letters" aria-label="依字首跳至">
      <a v-for="g in groups" :key="g.id" :href="`#${g.id}`">{{ g.id === 'letter-other' ? '#' : g.letter }}</a>
    </nav>

    <div v-if="!found.length" class="empty">
      <p>找不到符合的術語。試試較短的關鍵字，或改選全部手冊。</p>
      <button type="button" @click="reset">清除條件</button>
    </div>

    <section v-for="g in groups" :key="g.id" :aria-labelledby="g.id">
      <h2 :id="g.id" class="letter" tabindex="-1">{{ g.letter }}</h2>
      <ul class="entries">
        <li v-for="e in g.items" :key="e.en" class="entry">
          <div class="en" lang="en">{{ e.en }}</div>
          <div class="senses">
            <div v-for="s in e.senses" :key="s.zh" class="sense">
              <div>
                <div class="zh">{{ s.zh }}</div>
                <div v-if="s.note" class="note">
                  <template v-for="(t, n) in bold(s.note)" :key="n"><strong v-if="n % 2">{{ t }}</strong><template v-else>{{ t }}</template></template>
                </div>
              </div>
              <div class="src">
                <div v-for="m in sources(s)" :key="m.code">
                  {{ m.code }}
                  <a v-for="slug in m.slugs" :key="slug" :href="withBase(m.path + slug)">{{ chapters[slug] }}</a>
                </div>
              </div>
            </div>
          </div>
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
.Glossary { margin-top: 24px; }

.search-label { display: block; margin-bottom: 8px; font-size: 14px; line-height: 20px; color: var(--vp-c-text-2); }
.search-box { position: relative; }
.search-box .ui-icon { position: absolute; top: 10px; left: 12px; width: 28px; height: 28px; color: var(--vp-c-text-2); pointer-events: none; }
.search {
  width: 100%;
  height: 48px;
  padding: 0 16px 0 48px;
  border: 1px solid transparent;
  border-radius: var(--ui-radius);
  background: var(--vp-c-bg-soft);
  color: var(--vp-c-text-1);
  font-size: 16px;   /* 小於 16px 時 iOS 會自動放大頁面 */
}
.search::placeholder { color: var(--vp-c-text-2); }
.search:hover { border-color: var(--vp-c-divider); }

.filters { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
.Glossary button {
  min-height: 40px;
  padding: 0 16px;
  border: 1px solid var(--vp-c-divider);
  border-radius: var(--ui-radius);
  font-size: 14px;
  color: var(--vp-c-text-1);
  transition: border-color 150ms ease;
}
.Glossary button:hover { border-color: var(--ui-border-hover); }
.Glossary button[aria-pressed='true'] {
  border-color: transparent;
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
  font-weight: 600;
}
.count { margin-left: 4px; font-size: 12px; font-weight: 400; font-variant-numeric: tabular-nums; }

.search:focus-visible,
.Glossary button:focus-visible,
.ambiguous summary:focus-visible,
.letters a:focus-visible { outline: 2px solid var(--vp-c-brand-1); outline-offset: 2px; }

.ambiguous { margin: 24px 0 0; font-size: 14px; line-height: 22px; }
.ambiguous summary { padding: 8px 0; color: var(--vp-c-brand-1); cursor: pointer; }
.ambiguous dl { margin: 8px 0 0; padding: 16px 20px; border-radius: var(--ui-radius); background: var(--vp-c-bg-soft); }
.ambiguous dl > div + div { margin-top: 12px; }
.ambiguous dt { font-weight: 600; }
.ambiguous dd { margin: 0; color: var(--vp-c-text-2); }

.status { margin: 16px 0 8px; font-size: 14px; color: var(--vp-c-text-2); font-variant-numeric: tabular-nums; }

.letters { display: flex; flex-wrap: wrap; margin-left: -8px; }
.letters a {
  min-width: 32px;
  padding: 6px 8px;
  text-align: center;
  font-size: 14px;
  line-height: 20px;
  border-radius: 6px;
  text-decoration: none;
}
.letters a:hover { background: var(--vp-c-brand-soft); }

.empty { padding: 32px 0; }
.empty p { margin: 0 0 16px; }

.Glossary h2.letter {
  margin: 40px 0 0;
  padding: 0 0 8px;
  border-top: 0;
  border-bottom: 1px solid var(--vp-c-divider);
  font-size: 20px;
  font-weight: 600;
  line-height: 28px;
}

.entries { margin: 0; padding: 0; list-style: none; }
.entry { margin: 0; padding: 12px 0; border-bottom: 1px solid var(--vp-c-divider); font-size: 14px; line-height: 22px; }
.en { overflow-wrap: anywhere; }
.zh { font-size: 16px; font-weight: 600; line-height: 24px; }
.note { color: var(--vp-c-text-2); }
.sense + .sense { margin-top: 12px; }
.src { margin-top: 4px; font-size: 12px; line-height: 20px; color: var(--vp-c-text-2); }
.src a { margin-left: 6px; font-weight: 400; }

@media (min-width: 768px) {
  .entry { display: grid; grid-template-columns: 2fr 5fr; gap: 24px; }
  .sense { display: grid; grid-template-columns: 3fr 2fr; gap: 24px; }
  .src { margin-top: 2px; }
}
</style>
