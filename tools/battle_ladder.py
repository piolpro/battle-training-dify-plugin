from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from utils.battle_client import BattleTrainingError, ladder


class BattleLadderTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            data = ladder(int(tool_parameters.get('limit') or 20))
        except BattleTrainingError as e:
            yield self.create_text_message(str(e))
            return
        yield self.create_json_message(data if isinstance(data, dict) else {"result": data})
        yield self.create_text_message(str(data)[:4000])
