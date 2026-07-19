<h1 align="center">Synergy Weaver</h1>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh.md"><b>繁體中文</b></a>
</p>

<p align="center">
  <a href="https://github.com/joneshong-skills/synergy-weaver/blob/main/LICENSE"><img src="https://img.shields.io/github/license/joneshong-skills/synergy-weaver?style=flat-square" alt="License"></a>
  <a href="https://github.com/joneshong-skills/synergy-weaver/stargazers"><img src="https://img.shields.io/github/stars/joneshong-skills/synergy-weaver?style=flat-square" alt="Stars"></a>
  <img src="https://img.shields.io/badge/version-0.2.0-blue?style=flat-square" alt="Version">
</p>

<p align="center">主動探索並建立技能、代理、Hook、MCP 與插件之間的整合 -- 搭建讓 1+1 > 2 的橋樑。</p>

---

## 功能特色

- **6 大整合面掃描** -- 掃描 Hook、技能、代理、MCP、插件與 CLI 工具，繪製所有整合節點
- **自動化整合提案** -- 透過工作流鏈、Hook 覆蓋率、代理親和性與新工具啟發式演算法，產生優先順序排列的整合建議
- **雙向交叉引用** -- 確保每一條 A 到 B 的連接都有對應的 B 到 A 引用
- **Hook 鏈與橋接腳本生成** -- 建立事件驅動的 Hook 項目與橋接腳本，在服務之間傳遞資料
- **代理委派執行** -- 使用 explorer、worker 與 reviewer 子代理分別負責掃描、執行與驗證階段
- **觸發索引重建** -- 整合變更後自動重建技能觸發索引

## 使用方式

**觸發短語**: 「整合工具」、「串接技能」、「技能連攜」、「連動檢查」、「integrate new tools」、「synergy check」、「integration audit」

```
# 完整生態系審計
synergy-weaver audit

# 整合新安裝的工具
synergy-weaver smart-search

# 掃描並提出整合建議
~/.local/bin/python3 ~/.claude/skills/synergy-weaver/scripts/scan_ecosystem.py \
  | ~/.local/bin/python3 ~/.claude/skills/synergy-weaver/scripts/propose_synergies.py
```

## 工作流程

1. **掃描 (SCAN)** -- 執行 `scan_ecosystem.py` 將 6 大整合面繪製為結構化 JSON
2. **提案 (PROPOSE)** -- 將掃描結果導入 `propose_synergies.py` 產生優先排序的提案；套用探索啟發法（工作流鏈、Hook 覆蓋率、代理親和性、新工具清單）
3. **展示 (PRESENT)** -- 以表格呈現提案，包含類型、來源、目標、動作與優先級；審計模式下同時顯示生態系健康指標
4. **執行 (EXECUTE)** -- 搭建橋樑：新增 Hook 鏈、技能交叉引用、代理映射更新、啟動腳本、觸發索引重建
5. **驗證 (VERIFY)** -- 驗證 JSON 格式、檢查腳本可執行性、確認雙向引用、核實觸發數量

## 整合

| 技能 | 關係 |
|------|------|
| **skill-graph** | 視覺化此技能所建立的連接 |
| **skill-curator** | 找出重複並合併；synergy-weaver 找出缺口並搭橋 |
| **skill-lifecycle** | synergy-weaver 是生命週期管線中的「整合審計」階段 |
| **forge** | 當 forge 安裝新元件時，呼叫 synergy-weaver 進行整合 |
| **sync-config** | 編織新連接後，sync-config 將變更同步至其他 CLI |

## 安裝

1. 將技能目錄複製或 clone 至 `~/.claude/skills/synergy-weaver/`
2. 確認 `scripts/scan_ecosystem.py` 與 `scripts/propose_synergies.py` 已就位
3. Claude Code 會透過 `SKILL.md` 自動探索此技能

## 授權

[MIT](LICENSE)
