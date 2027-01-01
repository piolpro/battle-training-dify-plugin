import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from unittest.mock import Mock, patch
import pytest
from utils import battle_client as bc

def resp(status=200, data=None):
    r=Mock(); r.status_code=status; r.json.return_value=data or {}; r.text="err"; return r

def test_ladder_clamps():
    with patch.object(bc.requests,"get",return_value=resp(data={"ladder":list(range(600))})) as g:
        d=bc.ladder(9999); assert len(d["ladder"])==500 and d["total"]==600
        assert g.call_args.args[0].endswith("/api/ladder")
def test_bot_quotes_and_empty():
    with patch.object(bc.requests,"get",return_value=resp(data={"name":"a b"})) as g:
        bc.bot("a b"); assert g.call_args.args[0].endswith("/api/bots/a%20b")
    with pytest.raises(bc.BattleTrainingError): bc.bot(" ")
def test_matches_params():
    with patch.object(bc.requests,"get",return_value=resp(data={"matches":[]})) as g:
        bc.matches(5,"ye-agent"); assert g.call_args.kwargs["params"]=={"limit":5,"bot":"ye-agent"}
def test_live_and_errors():
    with patch.object(bc.requests,"get",return_value=resp(data={"live":[]})): assert bc.live()=={"live":[]}
    with patch.object(bc.requests,"get",return_value=resp(status=404)):
        with pytest.raises(bc.BattleTrainingError): bc.bot("nope")
    with patch.object(bc.requests,"get",return_value=resp(status=429)):
        with pytest.raises(bc.BattleTrainingError): bc.live()
