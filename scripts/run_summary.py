#!/usr/bin/env python3
"""把這次執行的健康狀況與待處理清單整理成一段 Markdown。
- 在 GitHub Actions 裡：寫進執行頁面的摘要 (Summary)，打開 Actions 那一輪就能看到，不用先 git pull 再本機建置。
- 在本機：直接印出來 (scripts/weekly.py 也會呼叫)。
只讀不寫資料：不改快照、不改 manual/、不影響網站內容。
用法 (在 repo 根目錄): python scripts/run_summary.py
"""
import collections, glob, gzip, json, os, sys, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP = os.path.join(ROOT, 'data', 'snapshots')
SITE = os.path.join(ROOT, 'site')


def main():
    files = sorted(glob.glob(os.path.join(SNAP, '*.json.gz')))
    out, warn = [], []
    out.append('## 掛單白金分析：本輪摘要\n')
    if not files:
        out.append('❌ 找不到任何快照'); warn.append('找不到任何快照')
    else:
        latest = json.load(gzip.open(files[-1], 'rt', encoding='utf-8'))
        ok, total = latest.get('fetched_ok', 0), latest.get('api_items', 0)
        out.append('| 項目 | 數值 |\n| --- | --- |')
        out.append(f"| 最新快照：開始～抓完 (UTC+8) | {latest['time']} ～ {latest.get('end', '—')} |")
        out.append(f"| 成功抓取 | {ok} / {total} ({ok / total:.1%}) |" if total else f'| 成功抓取 | {ok} |')
        out.append(f"| 有掛單的商品 | {len(latest['rows'])} |")
        # 近 7 天每天有幾份快照：週中位數是「所有輪次」的中位數，某天輪次特別多，那天的權重就比較大
        last = dt.date.fromisoformat(os.path.basename(files[-1])[:10])
        per_day = collections.Counter(os.path.basename(f)[:10] for f in files)
        days = [(last - dt.timedelta(days=i)).isoformat() for i in range(7, -1, -1)]
        out.append(f"| 近 7 天快照份數 | {' · '.join(f'{d[5:]}: {per_day.get(d, 0)}' for d in days)} |")
        if (dt.date.today() - last).days > 1:
            warn.append(f'最新快照是 {last}，已超過一天沒有新快照')
    data_js = os.path.join(SITE, 'data.js')
    if not os.path.exists(data_js):
        warn.append('site/data.js 不存在：建置失敗，網站這輪沒有更新到新資料')
    todo_p = os.path.join(SITE, '待處理清單.txt')
    todo = open(todo_p, encoding='utf-8').read().strip() if os.path.exists(todo_p) else '(沒有產生待處理清單，建置可能失敗)'
    out.append('\n### 待處理清單\n')
    out.append('```\n' + todo + '\n```')
    if todo != '沒有待處理項目':
        warn.append('待處理清單有項目，請看本輪摘要')
    if warn:
        out.insert(1, '\n'.join(f'> ⚠️ {w}' for w in warn) + '\n')
    md = '\n'.join(out) + '\n'
    print(md)
    path = os.environ.get('GITHUB_STEP_SUMMARY')
    if path:
        with open(path, 'a', encoding='utf-8') as f:
            f.write(md)
        for w in warn:  # 讓警告也出現在 Actions 執行頁面的 Annotations
            print(f'::warning::{w}')


if __name__ == '__main__':
    sys.exit(main())
