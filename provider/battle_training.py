from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from utils.battle_client import BattleTrainingError, battle_get


class BattleTrainingProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # No credentials: public read-only API. Probe status endpoint.
        try:
            battle_get("/api/ladder", timeout=10.0)
        except BattleTrainingError as e:
            raise ToolProviderCredentialValidationError(str(e)) from e
