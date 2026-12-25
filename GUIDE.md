# 設定、排錯與日常維護

[回到第一次安裝](README.md) · [官方常見問題](https://docs.ollama.com/faq)

## 依電腦選模型

B 代表十億個參數。數字大通常需要更多資源。以下是保守的起點，下載量並不等於運行需要的記憶體。可用記憶體、顯示卡、同時開啟的程式都會影響速度。

| 電腦記憶體 | 模型 | 約下載量 | 適合先試 |
|---|---|---|---|
| 不確定或低於 8 GB | qwen2.5:0.5b | 400 MB | 短句測試，可能仍跑不動 |
| 8 GB | qwen2.5:1.5b | 1 GB | 簡短問答 |
| 16 GB | qwen2.5:3b | 1.9 GB | 條列摘要 |
| 32 GB 以上 | qwen2.5:7b | 4.7 GB | 改寫、較複雜的指令 |

只選一個。例如果選 3b，執行 `ollama pull qwen2.5:3b`，再執行 `ollama run qwen2.5:3b`。如要套用專案設定，同時修改 Modelfile 第一行為 `FROM qwen2.5:3b`。各版本授權可能不同，商用或散布前核對模型頁。

## 調整回答方式

用純文字編輯器開啟 Modelfile，儲存成 UTF-8，保留原檔名，不加 .txt。每次只改一項，方便比較。

| 欄位 | 目前值 | 何時改 |
|---|---|---|
| FROM | qwen2.5:1.5b | 換成 ollama list 顯示的模型名稱 |
| SYSTEM | 繁體中文與生活例子 | 例如改為「用繁體中文列出三個重點，不補充原文沒有的資訊。」 |
| temperature | 0.3 | 摘要試 0.1，腦力激盪試 0.7。低值也可能答錯 |
| num_ctx | 2048 | 一次能處理的文字單位總量，包含問題、對話和回答。有餘裕再試 4096 |
| num_predict | 512 | 回答長度上限，常被截斷可試 768。文字單位 token 和中文字數不同 |

儲存後，在相同資料夾重新執行以下指令。建立同名設定會取代原設定。若已有自己的 my-tw，先換個名字。

```
ollama create my-tw -f Modelfile
ollama show my-tw --modelfile
ollama run my-tw
```

## 遇到錯誤時，先找畫面上的關鍵字

| 現象 | 處理方式 |
|---|---|
| command not found 或無法辨識 ollama | 關閉終端機再開。仍失敗就重開 Ollama，確認安裝命令列工具 |
| could not connect 或 connection refused | Windows、Mac 開啟 Ollama。Linux 用 `sudo systemctl restart ollama`。無 systemd 時，另開視窗執行 `ollama serve` 並保持開啟 |
| address already in use | 可能已有服務，先試 `ollama list`。正常就不用再執行 serve |
| pull 失敗 | 核對模型拼法及網路，確認磁碟空間，重跑同一條 pull。公司網路請向管理員確認代理設定 |
| 找不到 Modelfile | 輸入 `dir` 或 `ls`，確認所在資料夾及副檔名，先解壓縮 |
| requires more system memory | 關掉大型程式，停用其他模型，改用 0.5b，縮短輸入並降低 num_ctx |
| 回覆慢 | 首次需載入模型。生成時另開視窗執行 `ollama ps`，看 PROCESSOR。CPU 也能運行。若預期使用 GPU，檢查[支援清單與驅動](https://docs.ollama.com/gpu) |
| 回答變簡體 | 確認使用 my-tw，重新建立設定，問題加上「請用繁體中文」 |

## 使用自己的程式呼叫 AI

先建立 my-tw。若有 Python 3，可在本資料夾執行 Windows 的 `py ask.py` 或 Mac、Linux 的 `python3 ask.py`。每次只問一題，不保存對話。其他支援 Ollama 的應用程式可填入 `http://127.0.0.1:11434`，模型選 my-tw。

本機 API 預設沒有登入保護。保留本機位址，避免開放防火牆或對外轉發。下載和更新會連網。離線使用請選本專案列出的本地模型，避免雲端模型與外部搜尋工具。共用電腦注意終端機記錄，勿輸入密碼。

## 更新與釋放空間

在聊天中先用 /bye 離開，回到終端機。

- **看硬碟用量**　`ollama list` 顯示已下載模型。共用的檔案只佔一份空間。
- **釋放記憶體**　`ollama stop my-tw`。保留硬碟檔案，下次可直接 run。
- **更新**　從原下載頁更新 Ollama。重跑原本的 pull 更新模型，再重新 create 套用新版本。
- **移除**　確定不再使用才執行 `ollama rm my-tw`，再用 `ollama rm qwen2.5:1.5b` 移除基底。若選別的版本，依 list 替換名稱。
