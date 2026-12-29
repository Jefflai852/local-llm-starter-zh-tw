# 我的第一個本地 AI

**新增 [拾頁私人知識庫](KNOWLEDGE.md)**　可拖入文件、寫筆記、搜尋原文，亦可連接本機 AI。

在自己的電腦上，用繁體中文跟 AI 聊天。**第一次下載需要網路，完成後可以拔掉網路再問一次。** 不需 API 金鑰、Python 或獨立顯示卡。

**第一次用？** 在 GitHub 按綠色 Code → Download ZIP → 解壓縮 → 雙擊 **start.html**。選系統與記憶體，依序複製指令。網頁只產生教學，不會替你執行指令。也可以直接跟著下面做。

## 1　準備電腦

Ollama 是負責運行模型的程式。Qwen 是要下載的模型。先裝一個程式，再選一個模型即可。

| 系統 | 查看記憶體 | 安裝及開啟指令視窗 |
|---|---|---|
| Windows | 設定 → 系統 → 關於 → 已安裝 RAM | [下載安裝檔](https://ollama.com/download/windows)，執行 OllamaSetup.exe，開啟 Ollama，再從開始選單搜尋 PowerShell |
| macOS |  → 關於這台 Mac | [下載 Mac 版](https://ollama.com/download/mac)，把 Ollama 放入「應用程式」並開啟，允許安裝命令列工具。按 ⌘ 空白鍵搜尋「終端機」 |
| Linux | 終端機輸入 `free -h` 看 Mem 的 total | 按 Ctrl + Alt + T，照下方 Linux 步驟安裝 |

先確認下載頁列出的系統需求。建議至少 8 GB 記憶體，最小方案先留 5 GB 磁碟空間。兩者不同，記憶體影響能否運行，磁碟空間決定能存多少模型。

**僅 Linux** 在有 curl 和 systemd 的電腦上，逐行執行。第二行可檢閱[官方安裝程式](https://ollama.com/download/linux)，按 q 離開。確認信任後再執行第三行，可能需要管理員密碼。

```sh
curl -fsSL https://ollama.com/install.sh -o ollama-install.sh
less ollama-install.sh
sh ollama-install.sh
sudo systemctl enable --now ollama
```

## 2　下載第一個模型

在剛開的指令視窗貼上一行，按 Enter，等完成再貼下一行。

```
ollama --version
ollama list
ollama pull qwen2.5:1.5b
```

看到版本號、模型清單標題（空白也正常），最後看到 success 就完成了。下載約 1 GB。若清單連不上，先看[排錯指南](GUIDE.md)。

## 3　開始聊天

```
ollama run qwen2.5:1.5b
```

等到看到 >>>，直接輸入下面的句子，按 Enter。

> 請用繁體中文，把「明天下午三點開會，記得帶報表」整理成時間和待辦兩項。

能看到回答就表示運行成功。核對有沒有保留「明天下午三點」和「帶報表」。小模型偶爾會答錯，重要資料請自行核對。

- 再問「改成一行提醒」試試連續對話。
- 輸入 `/bye` 返回指令視窗。下次只要重做第 3 步。
- 要測離線，先退出聊天，關閉 Wi-Fi 並拔除網路線，再執行第 3 步，換一道新問題。

## 4　讓它記住你的回答偏好

在解壓縮後、看得到 Modelfile 的資料夾開啟終端機。Windows 在資料夾空白處按右鍵選「在終端機中開啟」。Mac 可在終端機輸入 `cd `（留空格），拖入資料夾再按 Enter。Linux 可在資料夾按右鍵開啟終端機。

```
ollama create my-tw -f Modelfile
ollama run my-tw
```

試問「什麼是記憶體？」。my-tw 使用固定的繁體中文指示，不會自動學習個人資料。要改語氣、換模型或串接其他程式，請看[設定與維護](GUIDE.md)。

[模型大小與授權](https://ollama.com/library/qwen2.5) · [Ollama 文件](https://docs.ollama.com/) · [設定檔規格](https://docs.ollama.com/modelfile)
