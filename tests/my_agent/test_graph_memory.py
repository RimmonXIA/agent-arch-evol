import pytest
from tests.support.pass_signals import assert_graph_memory

pytestmark = pytest.mark.live

def test_graph_memory_path(run_agent):
    trace = run_agent("graph_memory", "graph_memory_path")
    assert_graph_memory(trace)
