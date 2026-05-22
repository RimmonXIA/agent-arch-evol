from pathlib import Path
import yaml

def test_gaps_yaml_loads():
    data = yaml.safe_load(Path("scenarios/gaps.yaml").read_text())
    fixtures = data.get("fixtures", {})
    assert "reflection_quality" in fixtures
    assert len(fixtures) >= 10
