import { defineConfig } from 'vitepress'

const ATP = '/atp-4-02.11/'
const TC = '/ranger-handbook/'
const NAV = '/tc-3-25.26/'

const atpSidebar = [
  {
    text: 'PART ONE — 傷患處置',
    collapsed: false,
    items: [
      { text: '01｜傷患處置', link: `${ATP}01-casualty-response` },
      { text: '02｜傷患脫離與搬運', link: `${ATP}02-extraction-movement` }
    ]
  },
  {
    text: 'PART TWO — 戰術戰傷救護',
    collapsed: false,
    items: [
      { text: '03｜戰術戰傷救護基礎', link: `${ATP}03-tccc-fundamentals` },
      { text: '04｜大量出血控制（M）', link: `${ATP}04-massive-bleeding` },
      { text: '05｜呼吸道控制（A）', link: `${ATP}05-airway` },
      { text: '06｜呼吸與換氣控制（R）', link: `${ATP}06-respiration-ventilation` },
      { text: '07｜循環控制（C）', link: `${ATP}07-circulation` },
      { text: '08｜低體溫控制（H）', link: `${ATP}08-hypothermia` },
      { text: '09｜二次傷勢評估', link: `${ATP}09-secondary-assessment` },
      { text: '10｜眼部創傷', link: `${ATP}10-eye-trauma` },
      { text: '11｜頭部傷勢', link: `${ATP}11-head-injury` },
      { text: '12｜燒傷', link: `${ATP}12-burns` },
      { text: '13｜骨折與固定', link: `${ATP}13-fractures-splinting` },
      { text: '14｜其他二次傷勢的應急技術', link: `${ATP}14-other-field-techniques` },
      { text: '15｜傷患監測與後送準備', link: `${ATP}15-monitoring-evac-prep` }
    ]
  },
  {
    text: 'PART THREE — 特定傷病照護',
    collapsed: false,
    items: [
      { text: '16｜叮咬與螫傷', link: `${ATP}16-bites-stings` },
      { text: '17｜氣候與環境傷害', link: `${ATP}17-environmental-injuries` },
      { text: '18｜鐮刀型血球特徵', link: `${ATP}18-sickle-cell-trait` },
      { text: '19｜CBRN 環境急救', link: `${ATP}19-cbrn-first-aid` },
      { text: '20｜戰鬥與作戰壓力控制', link: `${ATP}20-combat-operational-stress` }
    ]
  },
  {
    text: '附錄',
    collapsed: false,
    items: [
      { text: 'A｜急救包與核定醫材清單', link: `${ATP}app-a-aid-kits-amal` },
      { text: 'B｜救援裝備', link: `${ATP}app-b-rescue-equipment` }
    ]
  },
  {
    text: '其他',
    collapsed: false,
    items: [
      { text: '原文勘誤彙整', link: '/errata' }
    ]
  }
]

const tcSidebar = [
  {
    text: '書前',
    collapsed: false,
    items: [
      { text: '前言與導言', link: `${TC}00-preface-introduction` }
    ]
  },
  {
    text: '正文',
    collapsed: false,
    items: [
      { text: '01｜領導', link: `${TC}01-leadership` },
      { text: '02｜作戰', link: `${TC}02-operations` },
      { text: '03｜火力支援', link: `${TC}03-fire-support` },
      { text: '04｜通訊', link: `${TC}04-communications` },
      { text: '05｜爆破', link: `${TC}05-demolitions` },
      { text: '06｜行進', link: `${TC}06-movement` },
      { text: '07｜巡邏', link: `${TC}07-patrols` },
      { text: '08｜戰鬥演練', link: `${TC}08-battle-drills` },
      { text: '09｜軍事登山', link: `${TC}09-military-mountaineering` },
      { text: '10｜機槍運用', link: `${TC}10-machine-gun-employment` },
      { text: '11｜城鎮作戰', link: `${TC}11-urban-operations` },
      { text: '12｜水上作戰', link: `${TC}12-waterborne-operations` },
      { text: '13｜車載巡邏', link: `${TC}13-mounted-patrol-operations` },
      { text: '14｜航空', link: `${TC}14-aviation` },
      { text: '15｜戰術戰傷救護', link: `${TC}15-tactical-combat-casualty-care` }
    ]
  },
  {
    text: '附錄',
    collapsed: false,
    items: [
      { text: 'A｜資源', link: `${TC}app-a-resources` },
      { text: 'B｜速查卡', link: `${TC}app-b-quick-reference-cards` }
    ]
  },
  {
    text: '其他',
    collapsed: false,
    items: [
      { text: '詞彙表（Glossary）', link: `${TC}glossary` }
    ]
  }
]

const navSidebar = [
  {
    text: '第一部　地圖判讀',
    collapsed: false,
    items: [
      { text: '01｜訓練策略', link: `${NAV}01-training-strategy` },
      { text: '02｜地圖', link: `${NAV}02-maps` },
      { text: '03｜圖廓資料與符號', link: `${NAV}03-marginal-information-symbols` },
      { text: '04｜方格', link: `${NAV}04-grids` },
      { text: '05｜比例尺與距離', link: `${NAV}05-scale-distance` },
      { text: '06｜方向', link: `${NAV}06-directions` },
      { text: '07｜透明圖', link: `${NAV}07-overlays` }
    ]
  },
  {
    text: '第二部　地面導航',
    collapsed: false,
    items: [
      { text: '08｜導航裝備與方法', link: `${NAV}08-navigation-equipment-methods` },
      { text: '09｜標高與起伏', link: `${NAV}09-elevation-relief` },
      { text: '10｜地形對照', link: `${NAV}10-terrain-association` },
      { text: '11｜乘車地面導航', link: `${NAV}11-mounted-land-navigation` },
      { text: '12｜各類地形的導航', link: `${NAV}12-terrain-types` },
      { text: '13｜單位訓練計畫擬訂', link: `${NAV}13-unit-training` }
    ]
  },
  {
    text: '附錄',
    collapsed: false,
    items: [
      { text: 'A｜地圖折疊技巧', link: `${NAV}app-a-map-folding` },
      { text: 'B｜聯合作戰圖', link: `${NAV}app-b-joint-operations-graphics` },
      { text: 'C｜外國地圖', link: `${NAV}app-c-foreign-maps` },
      { text: 'D｜草圖', link: `${NAV}app-d-sketches` },
      { text: 'E｜度量單位與換算係數', link: `${NAV}app-e-units-of-measure` },
      { text: 'F｜M2 指北針', link: `${NAV}app-f-m2-compass` },
      { text: 'G｜全球定位系統', link: `${NAV}app-g-gps` },
      { text: 'H｜精密輕型 GPS 接收機（PLGR）', link: `${NAV}app-h-plgr` },
      { text: 'I｜國防先進 GPS 接收機（DAGR）', link: `${NAV}app-i-dagr` },
      { text: 'J｜定向運動', link: `${NAV}app-j-orienteering` },
      { text: 'K｜其他輔助裝備', link: `${NAV}app-k-additional-aids` }
    ]
  },
  {
    text: '書後',
    collapsed: false,
    items: [
      { text: '縮寫詞彙表', link: `${NAV}glossary` }
    ]
  }
]

export default defineConfig({
  lang: 'zh-TW',
  title: '自主訓練知識庫',
  description:
    '急救、步兵與核生化防護的手冊翻譯與個人筆記，僅供訓練參考。',

  base: '/notesforselftraining/',
  cleanUrls: true,
  lastUpdated: true,

  head: [
    ['link', { rel: 'preconnect', href: 'https://fonts.googleapis.com' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' }],
    ['link', {
      href: 'https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;600&display=swap',
      rel: 'stylesheet'
    }]
  ],

  themeConfig: {
    siteTitle: '自主訓練知識庫',
    nav: [
      { text: '首頁', link: '/' },
      {
        text: '急救',
        items: [
          { text: '急救知識查找', link: 'https://kopulin.github.io/tccc-notes/', target: '_self' },
          { text: 'ATP 4-02.11 傷患處置', link: ATP },
          { text: 'ATP 4-02.11 原文勘誤', link: '/errata' }
        ]
      },
      {
        text: '步兵',
        items: [
          { text: 'TC 3-21.76 遊騎兵手冊', link: TC },
          { text: 'TC 3-25.26 地圖判讀與地面導航', link: NAV }
        ]
      },
      { text: '術語表', link: '/glossary' }
    ],

    sidebar: {
      [ATP]: atpSidebar,
      '/errata': atpSidebar,
      [TC]: tcSidebar,
      [NAV]: navSidebar
    },

    search: {
      provider: 'local',
      options: {
        locales: {
          root: {
            translations: {
              button: { buttonText: '搜尋', buttonAriaLabel: '搜尋' },
              modal: {
                displayDetails: '顯示詳情',
                noResultsText: '找不到相關內容',
                resetButtonTitle: '清除查詢',
                footer: { selectText: '選擇', navigateText: '切換', closeText: '關閉' }
              }
            }
          }
        }
      }
    },

    outline: { label: '本頁目錄', level: [2, 3] },
    docFooter: { prev: '上一章', next: '下一章' },
    darkModeSwitchLabel: '深色模式',
    lightModeSwitchTitle: '切換至淺色模式',
    darkModeSwitchTitle: '切換至深色模式',
    returnToTopLabel: '回到頂部',
    sidebarMenuLabel: '選單',
    lastUpdatedText: '最後更新',

    footer: {
      message:
        '翻譯手冊原文為美國聯邦政府公開刊物（ATP 4-02.11、TC 3-21.76，U.S. Government work，公有領域）。譯文非官方版本，僅供訓練參考，實際操作一律以英文原文為準。',
      copyright: '譯文 © 2026 kopulin｜依原文授權以公有領域方式釋出'
    }
  },

  // 手冊首頁 features 的 icon 只寫圖示名稱（見 theme/icons.css），在這裡轉成標籤
  transformPageData(pageData) {
    for (const f of pageData.frontmatter.features ?? []) {
      if (/^[a-z-]+$/.test(f.icon)) f.icon = `<span class="ui-icon icon-${f.icon}"></span>`
    }
  },

  markdown: {
    lineNumbers: false,
    // 引用區塊（來源說明、圖例）原稿每項一行，換行照樣顯示
    config(md) {
      md.core.ruler.push('blockquote-breaks', ({ tokens }) => {
        let depth = 0
        for (const t of tokens) {
          if (t.type === 'blockquote_open') depth++
          else if (t.type === 'blockquote_close') depth--
          else if (depth && t.type === 'inline') {
            for (const c of t.children ?? []) if (c.type === 'softbreak') c.type = 'hardbreak'
          }
        }
      })
    }
  }
})
