# Colony Flow 攻略網

左側選關，右側看點擊流程。已收錄 **994～1240，共247關**；接續研究1241～1300。相鄰新關卡的YouTube查詢開始至少間隔3分鐘，累積五關後上傳合併。

## 開啟 GitHub Pages

在本倉庫 **Settings → Pages → Build and deployment**：

- Source：Deploy from a branch
- Branch：`main`
- Folder：`/docs`
- Save

發布後使用GitHub顯示的網址（預期為 `https://bstzeng.github.io/colony/`）。這個私人倉庫是否可啟用Pages，依帳戶方案與倉庫設定而定；本工作沒有更改倉庫可見性。

## 網頁功能

- 搜尋／選關、上一關／下一關、可直接連結 `#1106`。
- 簡明流程：原始欄位、色塊、數字、HEX、連動與所需空格。
- 勾選進度（僅存瀏覽器）、複製簡易攻略、跳至原影片檢查點。
- 完整JSON保留色票、原始攻略、原欄位、來源與成功實測的逐步等待紀錄，可供後續agent核對操作。
- 已實測／影片核對分開標示。影片時間不是固定點擊延遲；色名僅輔助閱讀，以色碼、數字與卡體共同確認。

## 資料與維護

網站根目錄：[`docs/`](docs/)。既有 `level-1000/`、`level-1001/` 與來源清單保留。

```sh
python3 scripts/import-guides.py /Users/patrick/Desktop/codex/iphone_use
python3 scripts/validate-guides.py
node --check docs/assets/app.js
python3 -m http.server 8765 --directory docs
```

完整後續流程見 [RESEARCH-WORKFLOW.md](RESEARCH-WORKFLOW.md)，可續接進度在 [.automation/progress.json](.automation/progress.json)。排程只研究、不進遊戲、不使用道具或金幣；遇到機器人驗證停止。
