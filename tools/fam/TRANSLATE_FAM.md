# 家庭生活 App ja/id/ceb 翻譯規則（每週一位助手）
來源：wk/N.src.txt，每行 `索引<TAB>繁中原文<TAB>英文`，共 165 行。為 ja（日語）、id（印尼語）、ceb（宿霧語 Cebuano）各寫 wk/<lang>/N.txt：每行 `索引<TAB>譯文`，行數與索引完全一致。
- 以繁中為準，英文作輔助。口吻溫暖、貼近父母與孩子。文中的 ⏎ 保留。
- 經文：全部經文本文、書卷名與節號由程式自動帶入；譯文裡若引用經文，請用 `BIBLE=/home/claude/spch321-sudo/bible python3 vq.py <lang> Genesis.2.18` 取該語言聖經本文（ja 口語訳、id AYT、ceb Door43）；書名用英文全名且不含空白（1Samuel）。
- 風格與用語：先讀 wk/<lang>/1.txt 與 wk/1.src.txt 對照，沿用其中用語（「321之光」、四個年齡層名稱、爸爸媽媽等稱呼）。
- 只寫自己負責那一週，不跑 fam_asm.py、不改其他檔案。寫完用腳本確認行數、索引與 `{n}`、⏎ 都與來源一致。
