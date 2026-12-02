# 後續攻略整理流程

使用者授權：依序整理1201～1300；相鄰新關卡的YouTube查詢開始至少間隔3分鐘，每五關推送並合併一次。這是研究工作，不進遊戲、不扣生命、不花金幣、不用任何道具、不開廣告。遇到真正的人機驗證立即停止，不解驗證、不繞過。

## 目前執行狀態

使用者於2026-12-02要求恢復研究，從1201關接續至1300關，沿用每五關上傳合併與YouTube查詢開始至少間隔3分鐘。完成分析並匯入驗證後刪除原始下載影片，保留攻略、來源與關鍵影格。

## 依序研究，查詢至少間隔3分鐘

1. 工作區 `/Users/patrick/Desktop/codex/iphone_use`；倉庫 `colony-guide-site`，遠端 `bstzeng/colony`。先讀 `.automation/progress.json`、這份流程與 `colony-flow-walkthrough` skill。不要恢復舊的遊玩目標。
2. 防重疊：有正在運行的工作就不開另一份。檢查 `last_youtube_query_at`；新關卡查詢距上次查詢開始至少3分鐘，查詢前記錄時間。一關完成且間隔已滿，直接接續 `next_level`，不額外等待；未滿時保留續接點，後續喚醒繼續。若上次未完成，續做該關，不能跳號。
3. 依 skill 用 `find_latest.py --level N --limit 30 --timezone Asia/Taipei` 核對實際發布日期；逐支檢查最新完整影片的牌面與版本。標記「影片核對、尚未實測」，不能說與手機現況相符或已通關。保留核對範圍、來源網址、頻道、發布時間。
4. 依現有 `prep_colony_video.py` 與 `colony_video_review.py` 分析公開影片。重新確認裁切、五格取樣區、色票、白卡與空格差異。人工逐段核對下方原始欄位、每張初始數字、管線、快速同色接替、移位、等待條件，並確認完整清空結尾。色彩事件不是完成解法。AV1影片的OpenCV隨機跳轉曾出現影格時間偏移，重點片段與取色改以ffmpeg精確解碼或連續抽幀交叉驗證，不能將補位動畫當點擊。
5. 在 `colonyN/` 保存完整 `walkthrough.json`、`palette.json`、`color-sequence.csv`、來源及必要關鍵影格。使用逐步欄位 `step, original_column, cards[{original_column,color_id,hex,initial_count}], video_time_s, linked, wait_condition, note`。除原始詳細說明，務必用中文寫出該關具體等待／快速連點／重置中注意事項；不要只寫「有空位再點」。影片時間只能當參考，不能轉成固定延遲。
6. 完成完整核對後才執行 `python3 colony-guide-site/scripts/import-guides.py /Users/patrick/Desktop/codex/iphone_use`，再執行 `python3 colony-guide-site/scripts/validate-guides.py` 與 `node --check colony-guide-site/docs/assets/app.js`。檢查新關卡網頁資料可正常讀取，完整JSON中有供agent使用的資訊。不得捏造影片不清楚的內容，不得把未完成列入已整理。
7. 更新 `.automation/progress.json`：加入 `pending_levels`、`last_researched_level`、`next_level`，記錄開始及完成時間。少於五關時只保留本機，不推送、不合併。
8. 累積五關，或最後一批到1300不足五關時：先確認遠端main無衝突，以獨立分支開PR，只包含本批攻略與所需索引更新；通過檢查後推送並合併。使用者已明確授權每五關上傳合併，不需再次詢問。禁止強制推送。PR內寫明關卡範圍、來源核對與「影片核對，未實測」。建立PR後以Codex的create_attachment連結它。合併後清空pending，更新last_merged_level並保留PR/commit紀錄。
9. 實際完成1300並合併最後一批後，將進度標成complete，使用automation_update刪除已完成的排程，回報最後合併與可用關卡。真正CAPTCHA則標記blocked_captcha並暫停，其他網路／工具錯誤記錄原因保留續作點，不能假裝完成。

## 網站與發布

- `docs/` 為GitHub Pages靜態根目錄。無需npm安裝或建置；保持相對路徑，可部署於 `/colony/`。
- 不上傳整部影片、帳號畫面、手機資源截圖、cookies或登入資料。只發布攻略資料和必要公開來源開局圖片；原片分析與驗證完成後清理。
- `docs/data/N.json` 是簡明網頁及機器可讀資料，含 `rawGuide` 與成功實測時的 `liveActions`，不刪改原本已修正的實測順序。
- 節奏由Codex本執行緒heartbeat每3分鐘喚醒；任務仍在執行時不要啟動重疊研究。不是每3分鐘保證完成一關，遇到複雜關卡以正確性為先。

## 影片空間清理

使用者要求節省硬碟：每關完整分析、攻略資料匯入與驗證完成後，刪除本機下載的原始YouTube影片。保留來源網址、發布日期、攻略JSON、色票、CSV與關鍵截圖；未完成分析的影片暫留。需要重看時依保留來源重新取得。清理不代表恢復已暫停的研究。
