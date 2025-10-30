"""論文作成エージェントのツールをまとめるモジュール

すべてのツールをインポートし、使いやすい形で提供します。
"""

from .Literature_survey import literature_survey
from .writing_paper import writing_paper
from .AI_improvement import ai_improvement

# すべてのツールをリストとしてエクスポート
all_tools = [
    literature_survey,
    writing_paper,
    ai_improvement,
]

__all__ = [
    "literature_survey",
    "writing_paper",
    "ai_improvement",
    "all_tools",
]
