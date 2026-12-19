# Changelog

## v1.2.0 — 2026-12-19
- 逐場關鍵詞自動配空鏡（借鑑 MoneyPrinterTurbo 流水線模式，唔抄碼）：每場分鏡按標題／字幕／素材提示自動建議中英搜尋關鍵詞，一鍵去 Openverse（免 Key 圖片）或 Pixabay（有 Key 時影片）搜尋，加入即標記「素材庫空鏡」並入授權清單。
- Coverr 素材源入口：核實其授權頁（2026-12）內容可商用唔使鳴謝、API 要 Key 且 Demo 要鳴謝；本程式引導去 coverr.co 下載匯入，唔扮直連，唔可轉售原始片段／訓練 AI。
- Edge TTS 廣東話旁白引導：免費免 Key、zh-HK 三把聲（HiuMaan／HiuGaai／WanLung）＋語速，匯出旁白稿包連 edge-tts 生成指令；誠實標示瀏覽器唔可以直接連，要經桌面工具生成再匯入，匯入按場次號自動對位並用實際音長校準秒數，AI 合成聲音入鳴謝標示。
- 字幕時間軸對齊工具：按旁白句段長度估算每句秒數、調整每場秒數，匯出逐句時間碼對齊版 SRT。
- 批量多尺寸輸出：一鍵出齊 16:9 大螢幕＋9:16 Reels＋1:1 方版海報 PNG。
- 一鍵預設組合（學 MoneyPrinterTurboEasy 一鍵預設概念）：教堂婚禮／中式囍慶／旅拍電影／Reels 直版，一撳套用範本＋風格＋BPM＋尺寸＋字幕樣式；字幕樣式可調大小／位置／底襯，即時反映預覽同輸出。
- 產品比較文件加入 MoneyPrinterTurbo／MoneyPrinterTurboEasy／Concat 對照表。

## v1.1.0 — 2026-12-19
- 相片 EXIF 拍攝日期本機讀取、自動排序、一鍵按日期排入分鏡；重複相（檔案指紋）同低清相（<1280px）警告。
- 私隱版權把關：EXIF 定位清除副本下載、AI 生成畫面角落標示開關、音樂版權清單、QC 新增重複相／AI 標示／EXIF 項目。
- 名稱定案「緣影工坊 WedFilm Studio」、MIT 開源 LICENSE、公開 WebApp（GitHub Pages）準備完成。

## v1.0.0 — 2026-12-19
- 首版：10 個故事範本（童年雙線、三生三世等）、8 種風格、逐場分鏡編輯。
- 素材庫：上載本機素材、Openverse 真接 API（圖片＋音樂／音效）、Pixabay／Pexels 用戶 Key 真接、Freesound／Pixabay 音樂引導匯入、授權紀錄中心＋鳴謝匯出、內置示範素材同合成音效／音樂。
- 預覽播放：Ken Burns、轉場、字幕、音樂淡入、逐場音效、BPM 節拍建議。
- AI：BYOK 最多 5 槽（本地 Ollama／LM Studio 優先）、旁白生成（有 Key 真呼叫、無 Key 本機範本誠實標示）、逐場中英動畫提示詞＋提示詞包匯出。
- 輸出：WebM 影片（連音樂混音）、PNG 海報／邀請圖四尺寸、SRT、分鏡表、專案 JSON 匯出匯入、鳴謝清單。
- 一般／進階雙模式、繁簡英三語、長者 SEN 易用設定、教會模式零廣告、廣告示範位、新版本溫和提示。
- 專業輸出標準：1920×1080 預設（可選 4K）、直相模糊填滿、裁切焦點、風格 LUT 色調、開場標題＋謝幕、音樂淡入淡出／ducking、出片前 QC 紅黃綠燈、MP4 專業交付腳本 scripts/render_mp4.py（H.264+AAC、loudnorm -14 LUFS）；WebM 誠實標示預覽／分享版。
- 外部 AI 動畫配搭工作流：逐場來源標記、平台交接包（即夢／可靈／Runway／Luma／Pika／PixVerse／海螺／Vidu／Veo／本地 ComfyUI／AniStage）、首幀參考圖、匯入自動對位＋QC、成本估算、AI 來源鳴謝。
- v1.1 快速項提前入：訪問問題庫、風格套裝 PNG、現場播放包清單。路線圖見 docs/優化路線圖.md。
- Agent 路由器：預設 5 槽可加至 10、角色派工（編劇／旁白／分鏡／生圖／影片／語音／音樂／翻譯／QC）、能力標籤、免費本地優先、後備次序、測試連線、預算提醒、路由紀錄本機保存。
- 宗教背景問卷（自願可跳過、雙方分別揀、跨宗教平衡、經文標出處、教會零廣告）。
- iPad 主要驗收：PWA manifest/service worker/加入主畫面、直橫分屏版面、觸控 48px、安全區、深色跟系統；Safari 限制誠實標示。
- 三入口：WebApp PWA／離線單檔 HTML／桌面 FFmpeg 專業渲染伴侶；.nojekyll 備好，Pages 公開待 Kenny 批准。
- Concat 交接包（AGPL 外部配合，唔抄碼唔捆綁）。
- 按 2026-12-19 冇廣告定案：移除廣告示範位同去廣告開關，全版冇廣告。
- Kenny 批准定案：名稱「緣影工坊 WedFilm Studio」、MIT 開源（LICENSE 已加）、公開 WebApp（GitHub Pages，只上 GitHub）。
