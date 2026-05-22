import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_graph_finds_hops(run_fixture):
    r = run_fixture("12", "graph_path_08_12")
    assert r.output.get("found_path") is True
