#!/usr/bin/env python3
"""エージェントのローカルテスト用スクリプト"""

import sys
from pathlib import Path

# パスを追加
sys.path.insert(0, str(Path(__file__).parent))

from paper_create.agent import root_agent
from google.adk.runners import Runner


def test_agent():
    """エージェントの基本的な動作をテスト"""
    
    print("=" * 60)
    print("論文作成エージェントのテスト")
    print("=" * 60)
    print()
    
    # Runnerの作成
    runner = Runner(root_agent)
    
    # テストメッセージ
    test_message = "こんにちは！どのように論文作成をサポートできますか？"
    
    print(f"テストメッセージ: {test_message}")
    print()
    print("エージェントの応答:")
    print("-" * 60)
    
    # エージェントを実行
    response = runner.run(test_message)
    print(response)
    print("-" * 60)
    
    print()
    print("✅ テスト完了！")
    print()
    print("次のステップ:")
    print("1. adk web paper_create でWeb UIを起動")
    print("2. python paper_create/deploy.py でデプロイ手順を確認")


if __name__ == "__main__":
    test_agent()
