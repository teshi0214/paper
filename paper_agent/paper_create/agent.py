"""論文作成エージェントのメイン定義

このエージェントは学術論文の作成を支援します:
1. Literature Survey: 文献調査と情報収集
2. Writing Paper: 論文の構造化と執筆
3. AI Improvement: 論文の改善と仕上げ
"""

from google.adk.agents import Agent
from .tools import all_tools
from .prompt import SYSTEM_PROMPT
from . import settings

# エージェントの定義
root_agent = Agent(
    name=settings.AGENT_NAME,
    model=settings.DEFAULT_MODEL,
    instruction=SYSTEM_PROMPT,
    description=settings.AGENT_DESCRIPTION,
    tools=all_tools,
)

__all__ = ["root_agent"]
