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
  padding: 0 0 8px;
  border-top: 0;
  border-bottom: 1px solid var(--vp-c-divider);
  font-size: 20px;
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
  border: 1px solid transparent;
  background: var(--vp-c-bg-soft);
  color: inherit;
  text-decoration: none;
  transition: border-color 150ms ease;
}
a.card:hover { border-color: var(--vp-c-brand-1); }
a.card:focus-visible { outline: 2px solid var(--vp-c-brand-1); outline-offset: 2px; }

.code { font-size: 12px; line-height: 16px; color: var(--vp-c-text-2); }
.title { margin-top: 4px; font-size: 18px; font-weight: 600; line-height: 26px; color: var(--vp-c-text-1); }
a.card:hover .title { color: var(--vp-c-brand-1); }
.details { margin: 8px 0 20px; font-size: 14px; line-height: 22px; color: var(--vp-c-text-2); }

.tags { display: flex; gap: 8px; margin-top: auto; }
.tag { padding: 2px 8px; border: 1px solid transparent; font-size: 12px; line-height: 18px; }
.tag.translation { background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); }
.tag.note { background: var(--vp-c-bg-mute); color: var(--vp-c-text-1); }
.tag.status { border-color: var(--vp-c-text-2); color: var(--vp-c-text-2); }

.card.planned { background: transparent; border: 1px dashed var(--vp-c-divider); }
.card.planned .title { color: var(--vp-c-text-2); }
</style>
