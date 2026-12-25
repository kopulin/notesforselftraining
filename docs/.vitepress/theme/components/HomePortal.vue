<script setup lang="ts">
// 入口首頁：依 portal.ts 的分組顯示手冊與筆記卡片
import { withBase } from 'vitepress'
import { portal } from '../../portal'

const href = (link: string) => (link.startsWith('/') ? withBase(link) : link)
</script>

<template>
  <div class="HomePortal">
    <section v-for="g in portal" :key="g.text" class="group">
      <h2 class="group-title">{{ g.text }}</h2>
      <ul class="cards">
        <li v-for="i in g.items" :key="i.title">
          <!-- target="_self"：其他網站也在同一分頁開啟 -->
          <component
            :is="i.link ? 'a' : 'div'"
            :href="i.link ? href(i.link) : undefined"
            :target="i.link ? '_self' : undefined"
            :class="['card', { planned: !i.link }]"
          >
            <span class="top">
              <span class="tile"><span :class="['ui-icon', `icon-${i.icon}`]" /></span>
              <span v-if="i.link" :class="['ui-icon', 'go', i.link.startsWith('/') ? 'icon-arrow-right' : 'icon-new-window']" />
            </span>
            <span class="code">{{ i.code }}</span>
            <span class="title">{{ i.title }}</span>
            <span class="details">{{ i.details }}</span>
            <span class="tags">
              <span :class="['tag', i.kind === '翻譯' ? 'translation' : 'note']">{{ i.kind }}</span>
              <span v-if="i.status || !i.link" class="tag status">{{ i.status ?? '準備中' }}</span>
            </span>
          </component>
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
/* 首頁內文會套 .vp-doc 樣式，標題線與清單間距在這裡歸零 */
.group + .group { margin-top: 48px; }

.group-title {
  margin: 0 0 16px;
  padding: 0;
  border-top: 0;
  font-size: 18px;
  font-weight: 600;
  line-height: 28px;
  color: var(--vp-c-text-1);
}

.cards {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.cards li { margin: 0; }
@media (min-width: 640px) { .cards { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 960px) { .cards { grid-template-columns: repeat(3, 1fr); } }

.card {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 20px;
  border: 1px solid var(--vp-c-divider);
  border-radius: var(--ui-radius-card);
  background: var(--ui-card-bg);
  color: inherit;
  font-weight: 400;
  text-decoration: none;
  transition: border-color 200ms ease, box-shadow 200ms ease;
}
a.card:hover { border-color: var(--ui-border-hover); box-shadow: var(--ui-shadow-card); }
a.card:focus-visible { outline: 2px solid var(--vp-c-brand-1); outline-offset: 2px; }

.top { display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 16px; }
.tile {
  display: grid;
  place-items: center;
  width: 48px;
  height: 48px;
  border-radius: var(--ui-radius);
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
}
.tile .ui-icon { width: 36px; height: 36px; }
.go { color: var(--vp-c-text-3); transition: color 200ms ease, transform 200ms ease; }
.go.icon-new-window { width: 22px; height: 22px; }
a.card:hover .go { color: var(--vp-c-brand-1); }
a.card:hover .go.icon-arrow-right { transform: translateX(2px); }

.code { font-size: 12px; line-height: 16px; color: var(--vp-c-text-2); }
.title { margin-top: 4px; font-size: 18px; font-weight: 600; line-height: 28px; color: var(--vp-c-text-1); }
.details { margin: 4px 0 20px; font-size: 14px; line-height: 22px; color: var(--vp-c-text-2); }

.tags { display: flex; gap: 8px; margin-top: auto; padding-top: 16px; border-top: 1px dashed var(--vp-c-divider); }
.tag { padding: 2px 10px; border-radius: 6px; font-size: 12px; font-weight: 500; line-height: 20px; }
.tag.translation { background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); }
.tag.note { background: var(--ui-tag-bg); color: var(--vp-c-text-1); }
.tag.status { background: var(--ui-caution-bg); color: var(--ui-caution-text); }

.card.planned { border-color: transparent; background: var(--vp-c-bg-soft); }
.card.planned .title { color: var(--vp-c-text-2); }
.card.planned .tile { background: var(--ui-tag-bg); color: var(--vp-c-text-2); }
.card.planned .tag { background: var(--ui-tag-bg); color: var(--vp-c-text-2); }

@media (prefers-reduced-motion: reduce) {
  .card, .go { transition: none; }
  a.card:hover .go.icon-arrow-right { transform: none; }
}
</style>
