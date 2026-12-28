"""An input slot that no edge delivers into any more is back to "not yet
received": the port forgets the value the edge left (it was valid during its
dispatch only, and the sender may reuse its buffer) and waits for the slot
again. Before, the slot kept a reference to the sender's buffer, so a sound
whose edge was removed was still mixed in with whatever its buffer held."""

import numpy as np

from nonoha_core.data_type import DataType, PortValueType
from nonoha_core.node import (
    BaseNode,
    BaseNodeGraph,
    add_node_output_port,
    remove_node_output_port,
)
from nonoha_core.port import StaticTypeInputPort, StaticTypeOutputPort

F32 = PortValueType(DataType.Float32)


class Sender(BaseNode):
    """Reuses one output buffer for every dispatch, as audio nodes do."""

    def __init__(self, name: str):
        super().__init__(name, "Sender")
        self.out = StaticTypeOutputPort("out", [F32])
        self.outputs["out"] = self.out
        self._buffer = np.zeros(1, dtype=np.float32)

    def send(self, value: float):
        self._buffer[0] = value
        self.out.dispatch([self._buffer])


class Summer(BaseNode):
    """One input port with ``count`` slots; fires on the last slot only."""

    def __init__(self, name: str, count: int):
        super().__init__(name, "Summer")
        self.input = StaticTypeInputPort("in", [F32] * count)
        self.input.dispatch_flags = [False] * (count - 1) + [True]
        self.input.subscribe(id(self), self._on_input)
        self.inputs["in"] = self.input
        self.sums: list[float] = []

    def _on_input(self, values):
        self.sums.append(float(sum(v[0] for v in values)))


def _graph(*senders: str, slots: int = 2):
    graph = BaseNodeGraph("g", {})
    nodes = {name: Sender(name) for name in senders}
    for node in nodes.values():
        graph.add_node(node)
    mix = Summer("mix", slots)
    graph.add_node(mix)
    return graph, nodes, mix


def _round(nodes: dict[str, Sender], t: int):
    for scale, node in zip((10, 1, 100), nodes.values()):
        node.send(scale * t)


def test_a_removed_edge_no_longer_adds_the_senders_buffer():
    graph, nodes, mix = _graph("a", "b")
    graph.connect_nodes("a", "out", "mix", "in.0")
    graph.connect_nodes("b", "out", "mix", "in.1")
    for t in (1, 2, 3):
        _round(nodes, t)
    assert mix.sums == [11.0, 22.0, 33.0]

    graph.disconnect_nodes("a", "out", "mix", "in.0")
    for t in (4, 5, 6):
        _round(nodes, t)  # a goes on writing into its buffer: it must not be heard

    # Before the fix: 44, 55, 66 (a's buffer was still read through the slot)
    assert mix.sums == [11.0, 22.0, 33.0]
    assert mix.input.values_store[0] is None and mix.input.current_values is None


def test_an_edge_made_again_is_in_step_at_once():
    graph, nodes, mix = _graph("a", "b")
    graph.connect_nodes("a", "out", "mix", "in.0")
    graph.connect_nodes("b", "out", "mix", "in.1")
    _round(nodes, 1)
    graph.disconnect_nodes("a", "out", "mix", "in.0")
    _round(nodes, 2)
    _round(nodes, 3)
    graph.connect_nodes("a", "out", "mix", "in.0")  # passes a's latest (30) on
    _round(nodes, 4)

    assert mix.sums == [11.0, 44.0]  # nothing late, nothing kept from before


def test_a_slot_with_two_edges_is_kept_until_the_last_goes():
    graph, nodes, mix = _graph("a", "c", "b")
    graph.connect_nodes("a", "out", "mix", "in.0")
    graph.connect_nodes("c", "out", "mix", "in.0")
    graph.connect_nodes("b", "out", "mix", "in.1")
    nodes["a"].send(10)
    nodes["b"].send(1)
    assert mix.sums == [11.0]

    graph.disconnect_nodes("a", "out", "mix", "in.0")
    assert mix.input.values_store[0] is not None  # c still delivers there
    nodes["c"].send(100)
    nodes["b"].send(2)
    assert mix.sums == [11.0, 102.0]

    graph.disconnect_nodes("c", "out", "mix", "in.0")
    nodes["b"].send(3)
    assert mix.sums == [11.0, 102.0]


def test_removing_the_sender_node_forgets_its_value():
    graph, nodes, mix = _graph("a", "b")
    graph.connect_nodes("a", "out", "mix", "in.0")
    graph.connect_nodes("b", "out", "mix", "in.1")
    _round(nodes, 1)
    graph.remove_node("a")
    nodes["b"].send(2)

    assert mix.sums == [11.0]
    assert mix.input.values_store[0] is None


def test_an_output_port_that_goes_and_comes_back():
    graph, nodes, mix = _graph("a", "b")
    graph.connect_nodes("a", "out", "mix", "in.0")
    graph.connect_nodes("b", "out", "mix", "in.1")
    _round(nodes, 1)

    port = nodes["a"].out
    remove_node_output_port(nodes["a"], "out")  # the edge stays, as an invalid edge
    nodes["b"].send(2)
    assert mix.sums == [11.0] and mix.input.values_store[0] is None

    add_node_output_port(nodes["a"], port)  # delivers again: passes a's latest (10) on
    nodes["b"].send(3)
    assert mix.sums == [11.0, 13.0]


def test_a_whole_port_edge_forgets_the_latest_values():
    graph = BaseNodeGraph("g", {})
    a = Sender("a")
    graph.add_node(a)
    sink = Summer("sink", 1)
    graph.add_node(sink)
    graph.connect_nodes("a", "out", "sink", "in")
    a.send(5)
    assert sink.input.current_values is not None

    graph.disconnect_nodes("a", "out", "sink", "in")
    assert sink.input.current_values is None


def test_a_port_that_is_taken_away_leaves_the_new_one_alone():
    """Dropping the edges into a port that is going (the node replaces it)
    forgets nothing: the port goes with what it held, and its replacement
    holds nothing from those edges."""
    graph, nodes, mix = _graph("a", "b")
    graph.connect_nodes("b", "out", "mix", "in.1")
    nodes["b"].send(1)
    new_port = StaticTypeInputPort("in", [F32, F32])
    new_port.receive_value_with_index(0, [np.ones(1, dtype=np.float32)])
    graph.disconnect_all_from_node_input("mix", "in")
    mix.inputs["in"] = new_port

    assert new_port.values_store[0] is not None
    assert list(graph.get_edges()) == []


def test_the_graphs_input_edge_forgets_too():
    graph, nodes, mix = _graph("b")
    graph.add_input_port(StaticTypeInputPort("i", [F32]))
    graph.connect_input_to_node("i", "mix", "in.0")
    graph.connect_nodes("b", "out", "mix", "in.1")
    graph.inputs["i"].dispatch([np.array([7.0], dtype=np.float32)])
    nodes["b"].send(1)
    graph.disconnect_input_to_node("i", "mix", "in.0")
    nodes["b"].send(2)

    assert mix.sums == [8.0]
    assert mix.input.values_store[0] is None
