#!/usr/bin/env python3
"""每週維護一鍵跑完：git pull --rebase → 建置 → 摘要與待處理清單 →（可選）逐頁自檢。
取代手動輸入三、四個指令；任何一步失敗就停下來並說明是哪一步。
用法 (在 repo 根目錄):
  python scripts/weekly.py            # pull + 建置 + 摘要
  python scripts/weekly.py --check    # 再加上 check_site.py 逐頁自檢 (需要 playwright)
  python scripts/weekly.py --new      # 再加上 check_new_items.py (大更新後用，需要能連 api.warframe.market)
  python scripts/weekly.py --no-pull  # 不拉遠端 (離線或想用本機現有快照時)
"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable


def step(title, cmd):
    print(f'\n===== {title} =====', flush=True)
    r = subprocess.run(cmd, cwd=ROOT)
    if r.returncode != 0:
        sys.exit(f'\n❌ 「{title}」失敗 (結束碼 {r.returncode})，後面的步驟沒有執行。')


def main():
    args = set(sys.argv[1:])
    if '--no-pull' not in args:
        step('拉最新快照與 manual 修改 (git pull --rebase)', ['git', 'pull', '--rebase'])
    step('建置網站資料 (build_site.py)', [PY, os.path.join('scripts', 'build_site.py')])
    step('本輪摘要與待處理清單', [PY, os.path.join('scripts', 'run_summary.py')])
    if '--new' in args:
        step('市場上有、尚未分類的商品 (check_new_items.py)', [PY, os.path.join('scripts', 'check_new_items.py')])
    if '--check' in args:
        step('逐頁自檢 (check_site.py)', [PY, os.path.join('scripts', 'check_site.py')])
    todo = open(os.path.join(ROOT, 'site', '待處理清單.txt'), encoding='utf-8').read().strip()
    print('\n✅ 完成。' + ('待處理清單是空的，可以開始錄影前的設定。' if todo == '沒有待處理項目'
                         else '待處理清單有項目，先處理 site/待處理清單.txt。'))
    print('錄影前確認：右上「最新資料」時間、最少買單／賣單、隱藏項目已清空、語言與字級。')


if __name__ == '__main__':
    main()
