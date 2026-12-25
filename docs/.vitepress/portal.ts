// 入口首頁的內容清單：新增或調整手冊／筆記只改這裡

export interface PortalItem {
  code: string        // 小標：文件編號或來源
  title: string
  icon: string        // 圖示名稱，見 theme/icons.css
  details: string
  kind: '翻譯' | '個人筆記'
  link?: string       // 站內用 '/…/'，其他網站用完整網址；不填＝準備中，卡片不可點
  status?: string     // 有連結但尚未完成時的標籤，例如 '待驗收'
}

export interface PortalGroup {
  text: string
  items: PortalItem[]
}

export const portal: PortalGroup[] = [
  {
    text: '急救',
    items: [
      {
        code: 'TCCC／TECC／EMT',
        title: '急救知識查找',
        icon: 'tccc',
        details: '依 MARCH-PAWS 順序整理的急救筆記，另有後送、延長照護與心電圖判讀。',
        kind: '個人筆記',
        link: 'https://kopulin.github.io/tccc-notes/'
      },
      {
        code: 'ATP 4-02.11',
        title: '傷患處置：戰術戰傷救護與急救',
        icon: 'casualty',
        details: 'Casualty Response。全員與戰鬥救護員（CLS）程度的處置技能，20 章與 2 附錄。',
        kind: '翻譯',
        link: '/atp-4-02.11/'
      }
    ]
  },
  {
    text: '步兵',
    items: [
      {
        code: 'TC 3-21.76',
        title: '遊騎兵手冊',
        icon: 'commando',
        details: 'Ranger Handbook。領導、作戰、巡邏、戰鬥演練與登山等，15 章與 2 附錄。',
        kind: '翻譯',
        link: '/ranger-handbook/'
      },
      {
        code: 'ATP 3-21.8',
        title: '步兵排與班',
        icon: 'rifle',
        details: 'Infantry Rifle Platoon and Squad。計畫、行進、攻擊、防禦與巡邏。',
        kind: '翻譯'
      },
      {
        code: 'TC 3-25.26',
        title: '地圖判讀與地面導航',
        icon: 'map',
        details: 'Map Reading and Land Navigation。地圖、方位、地形判斷與導航。',
        kind: '翻譯',
        link: '/tc-3-25.26/',
        status: '待驗收'
      }
    ]
  },
  {
    text: '核生化防護',
    items: [
      {
        code: 'CBRN',
        title: 'CBRN 防護與應變筆記',
        icon: 'gas-mask',
        details: '化學、生物、輻射與核子危害的防護、偵檢、除汙與避難。',
        kind: '個人筆記'
      }
    ]
  }
]
