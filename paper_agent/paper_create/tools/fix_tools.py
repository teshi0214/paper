import os
import re

# 修正対象のファイル
files = ['Literature_survey.py', 'AI_improvement.py', 'writing_paper.py']

for filename in files:
    backup_file = f"{filename}.backup"
    
    # バックアップが存在すれば、それから復元
    if os.path.exists(backup_file):
        print(f"📄 {backup_file} から復元します...")
        with open(backup_file, 'r', encoding='utf-8') as f:
            content = f.read()
    elif os.path.exists(filename):
        print(f"📄 {filename} を修正します...")
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        print(f"⚠️  {filename} が見つかりません")
        continue
    
    # Annotated パターンを削除
    content = re.sub(r'Annotated\[([^\]]+),\s*"[^"]*"\]', r'\1', content)
    
    # typing モジュールのインポートを修正
    # Annotated だけをインポートしている場合は削除
    content = re.sub(r'from typing import Annotated\n', '', content)
    
    # Annotated を含む複数インポートから Annotated を削除
    content = re.sub(r'from typing import (.*?), Annotated(.*?)\n', r'from typing import \1\2\n', content)
    content = re.sub(r'from typing import Annotated, (.*?)\n', r'from typing import \1\n', content)
    
    # List を使っている場合、from typing import List を追加
    if 'List[' in content and 'from typing import' not in content:
        # import文の後に追加
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('import ') and not line.startswith('import typing'):
                lines.insert(i, 'from typing import List')
                break
        content = '\n'.join(lines)
    elif 'List[' in content and 'from typing import' in content and 'List' not in content:
        # 既存のfrom typing importにListを追加
        content = re.sub(
            r'from typing import ([^\n]+)',
            lambda m: f"from typing import List, {m.group(1)}" if 'List' not in m.group(1) else m.group(0),
            content,
            count=1
        )
    
    # 空の from typing import 行を削除
    content = re.sub(r'from typing import\s*\n', '', content)
    
    # ファイルに書き込み
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {filename} を修正しました")
    
    # 先頭20行を表示
    print(f"\n--- {filename} の先頭部分 ---")
    lines = content.split('\n')
    for i, line in enumerate(lines[:20], 1):
        print(f"{i:2}: {line}")
    print()

print("\n🎉 全ての修正が完了しました！")
print("\n次のコマンドでキャッシュをクリアしてください:")
print("rm -rf __pycache__/ ../__pycache__/ ../../__pycache__/")
print("\nその後、ADKサーバーを起動してください: adk web")
