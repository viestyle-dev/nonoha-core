import asyncio
from pathlib import Path

import numpy as np
import pytest

from nonoha_core.node import (
    BaseNode,
    BaseNodeGraph,
    Edge,
    NodeGraphPersist,
    add_node_input_port,
    add_node_output_port,
    remove_node_input_port,
    remove_node_output_port,
    replace_node_input_port,
    replace_node_output_port,
)
from nonoha_core.port import StaticTypeInputPort, StaticTypeOutputPort
from nonoha_core.data_type import DataType, PortValueType, PropertyDataType, name_to_port_value_type


def test_node_creation():
    class TestNode(BaseNode):
        def __init__(self, name: str):
            super().__init__(name, "Test")

    node = TestNode("test_node")
    assert node.name == "test_node"


class MockPersist(NodeGraphPersist):
    """Mock persist for testing."""

    def __init__(self):
        self.graph_properties_updates: list[dict[str, PropertyDataType]] = []
        self.node_updates: list[BaseNode] = []

    @property
    def data_dir_path(self) -> Path:
        return Path(".")

    def add_input_port(self, port: StaticTypeInputPort) -> None:
        pass

    def remove_input_port(self, port_name: str) -> None:
        pass

    def add_output_port(self, port: StaticTypeOutputPort) -> None:
        pass

    def remove_output_port(self, port_name: str) -> None:
        pass

    def add_node(self, node: BaseNode) -> None:
        pass

    def remove_node(self, node_name: str) -> None:
        pass

    def update_edges(self, edges: dict[tuple[str, str], Edge]) -> None:
        pass

    def update_node(self, node: BaseNode) -> None:
        self.node_updates.append(node)

    def update_properties(self, node: BaseNode) -> None:
        pass

    def update_graph_properties(self, properties: dict[str, PropertyDataType]) -> None:
        self.graph_properties_updates.append(properties.copy())


def test_nodegraph_set_properties_persists():
    """Test that BaseNodeGraph.set_properties() persists changes."""
    graph = BaseNodeGraph("test_graph", {"key1": "value1", "key2": 100})
    mock_persist = MockPersist()
    graph.set_persist(mock_persist)

    # Update properties
    graph.set_properties({"key1": "updated_value"})

    # Verify persist was called
    assert len(mock_persist.graph_properties_updates) == 1
    assert mock_persist.graph_properties_updates[0] == {
        "key1": "updated_value",
        "key2": 100,
    }

    # Verify graph properties are updated
    assert graph.properties["key1"] == "updated_value"
    assert graph.properties["key2"] == 100


def test_nodegraph_set_properties_without_persist():
    """Test that BaseNodeGraph.set_properties() works without persist."""
    graph = BaseNodeGraph("test_graph", {"key1": "value1"})

    # Should not raise even without persist
    graph.set_properties({"key1": "updated_value"})

    assert graph.properties["key1"] == "updated_value"


def test_nodegraph_set_properties_invalid_key():
    """Test that BaseNodeGraph.set_properties() rejects unknown keys."""
    graph = BaseNodeGraph("test_graph", {"key1": "value1"})
    mock_persist = MockPersist()
    graph.set_persist(mock_persist)

    # Try to set unknown key
    graph.set_properties({"unknown_key": "value"})

    # Persist should NOT be called for invalid key
    assert len(mock_persist.graph_properties_updates) == 0

    # Original properties should be unchanged
    assert graph.properties == {"key1": "value1"}


def test_nodegraph_set_properties_mixed_keys_applies_valid_and_skips_unknown(
    caplog,
):
    """Unknown keys are dropped per-key; valid keys still apply, and the
    notified change set equals the applied change set."""
    graph = BaseNodeGraph("test_graph", {"key1": "value1"})
    mock_persist = MockPersist()
    graph.set_persist(mock_persist)

    received: list[dict[str, PropertyDataType]] = []
    graph.subscribe_properties_changed(
        1, lambda properties: received.append(properties)
    )

    with caplog.at_level("WARNING"):
        graph.set_properties({"key1": "updated_value", "unknown_key": 1})

    assert graph.properties == {"key1": "updated_value"}
    assert received == [{"key1": "updated_value"}]
    assert len(mock_persist.graph_properties_updates) == 1
    assert mock_persist.graph_properties_updates[0] == {"key1": "updated_value"}
    assert any("unknown_key" in r.message for r in caplog.records)


# --- Helpers for port replacement tests ---


class SourceNode(BaseNode):
    """Node with a single output port."""

    def __init__(self, name: str, value_type: PortValueType):
        super().__init__(name, "Source")
        self._output = StaticTypeOutputPort("out", [value_type])
        self.outputs[self._output.name] = self._output

    def send(self, data: np.ndarray):
        self._output.dispatch([data])


class SinkNode(BaseNode):
    """Node with a single input port that records received data."""

    def __init__(self, name: str, value_type_list: list[PortValueType]):
        super().__init__(name, "Sink")
        self._input = StaticTypeInputPort("in", value_type_list)
        self._input.subscribe(id(self), self._on_input)
        self.inputs[self._input.name] = self._input
        self.received: list = []

    def _on_input(self, values):
        self.received.append(values)


def _make_graph_with_edge(
    source_type: PortValueType,
    sink_type_list: list[PortValueType],
    target_port_value_name: str = "in",
) -> tuple[BaseNodeGraph, SourceNode, SinkNode]:
    """Create a graph with SourceNode→SinkNode connected."""
    graph = BaseNodeGraph("g", {})
    src = SourceNode("src", source_type)
    snk = SinkNode("snk", sink_type_list)
    graph.add_node(src)
    graph.add_node(snk)
    graph.connect_nodes("src", "out", "snk", target_port_value_name)
    return graph, src, snk


# --- replace_node_output_port tests ---


def test_replace_output_port_preserves_compatible_edge():
    """Compatible output port replacement keeps the edge alive."""
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])

    # Replace output with same type
    new_out = StaticTypeOutputPort("out", [f32])
    replace_node_output_port(src, src._output, new_out)
    src._output = new_out

    # Edge should still work
    src.send(np.array([1.0], dtype=np.float32))
    assert len(snk.received) == 1

    # Edge should be valid
    edges = list(graph._edges.values())
    assert len(edges) == 1
    assert edges[0] is not None


def test_replace_output_port_invalidates_incompatible_edge():
    """Incompatible output port replacement marks the edge invalid."""
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])

    # Replace output with incompatible type (string)
    str_type = PortValueType(DataType.String)
    new_out = StaticTypeOutputPort("out", [str_type])
    replace_node_output_port(src, src._output, new_out)
    src._output = new_out

    # Edge should be invalid
    edges = list(graph._edges.values())
    assert len(edges) == 1
    assert edges[0] is None

    # No data should reach sink
    snk.received.clear()
    src._output.dispatch([np.array(["hello"])])
    assert len(snk.received) == 0


def test_replace_output_port_to_graph_output():
    """Output port replacement preserves edge to graph output port."""
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src = SourceNode("src", f32)
    graph.add_node(src)

    graph_out = StaticTypeOutputPort("graph_out", [f32])
    graph.add_output_port(graph_out)
    graph.connect_node_to_output("src", "out", "graph_out")

    # Replace source output with same type
    new_out = StaticTypeOutputPort("out", [f32])
    replace_node_output_port(src, src._output, new_out)
    src._output = new_out

    edges = list(graph._edges.values())
    assert len(edges) == 1
    assert edges[0] is not None


def test_replacing_an_output_does_not_make_edges_whose_key_names_no_port_or_value():
    """Kept as a loader keeps them: into a port that is not there, a value
    beyond the port's, a value written as no value is ("01" is not 1), and a
    value of an output of the graph (which is fed as a whole)."""
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src = SourceNode("src", f32)
    snk = SinkNode("snk", [f32, f32])
    graph.add_node(src)
    graph.add_node(snk)
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))
    targets = ("snk.gone", "snk.in.5", "snk.in.01", ".o.0")
    for target in targets:
        graph.add_invalid_edge("src.out", target)

    new_out = StaticTypeOutputPort("out", [f32])
    replace_node_output_port(src, src._output, new_out)
    src._output = new_out
    reached_o: list = []
    graph.outputs["o"].subscribe(1, reached_o.append)
    src.send(np.array([1.0], dtype=np.float32))

    assert snk._input.values_store == [None, None] and reached_o == []
    assert list(graph.get_edges()) == [("src.out", target) for target in targets]


# --- replace_node_input_port tests ---


def test_replace_input_port_preserves_compatible_edge():
    """Compatible input port replacement keeps the edge alive."""
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])

    # Replace input with same type
    new_in = StaticTypeInputPort("in", [f32])
    replace_node_input_port(snk, snk._input, new_in, snk._on_input)
    snk._input = new_in

    # Edge should still work
    src.send(np.array([2.0], dtype=np.float32))
    assert len(snk.received) == 1

    edges = list(graph._edges.values())
    assert len(edges) == 1
    assert edges[0] is not None


def test_replace_input_port_invalidates_incompatible_edge():
    """Incompatible input port replacement marks the edge invalid."""
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])

    # Replace input with incompatible type
    str_type = PortValueType(DataType.String)
    new_in = StaticTypeInputPort("in", [str_type])
    replace_node_input_port(snk, snk._input, new_in, snk._on_input)
    snk._input = new_in

    edges = list(graph._edges.values())
    assert len(edges) == 1
    assert edges[0] is None

    snk.received.clear()
    src.send(np.array([1.0], dtype=np.float32))
    assert len(snk.received) == 0


def test_replace_input_port_sub_value_edge():
    """Sub-value edge (out→in.0) is preserved after compatible input replace."""
    f32 = PortValueType(DataType.Float32)
    f32_2 = [f32, f32]

    graph, src, snk = _make_graph_with_edge(f32, f32_2, target_port_value_name="in.0")

    # Replace input with same types
    new_in = StaticTypeInputPort("in", f32_2)
    replace_node_input_port(snk, snk._input, new_in, snk._on_input)
    snk._input = new_in

    # Edge should be valid
    edges = list(graph._edges.values())
    assert len(edges) == 1
    assert edges[0] is not None

    # Sub-value receive stores value at index 0
    src.send(np.array([3.0], dtype=np.float32))
    assert new_in.values_store[0] is not None
    assert float(new_in.values_store[0][0]) == 3.0


def test_replace_input_port_keeps_the_dispatch_flags():
    """The flags are a setting of the port, not of its types."""
    f32, f64 = PortValueType(DataType.Float32), PortValueType(DataType.Float64)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
    snk._input.dispatch_flags = [True, False]

    same_count = StaticTypeInputPort("in", [f64, f64])
    replace_node_input_port(snk, snk._input, same_count, snk._on_input)
    assert same_count.dispatch_flags == [True, False]

    other_count = StaticTypeInputPort("in", [f64])
    replace_node_input_port(snk, same_count, other_count, snk._on_input)
    assert other_count.dispatch_flags == [False]


def test_replace_input_port_leaves_an_edge_whose_source_is_gone_invalid():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    graph.add_invalid_edge("src.gone", "snk.in")

    new_in = StaticTypeInputPort("in", [f32])
    replace_node_input_port(snk, snk._input, new_in, snk._on_input)

    assert [edge is not None for edge in graph._edges.values()] == [True, False]


def test_a_replaced_port_makes_an_invalid_edge_only_where_no_edge_joins_the_ports():
    """Two records between the same two ports (one of them could not be made):
    the edge that delivers goes on delivering, the other one stays invalid."""
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
    graph.add_invalid_edge("src.out", "snk.in.1")
    new_in = StaticTypeInputPort("in", [f32, f32])

    replace_node_input_port(snk, snk._input, new_in, snk._on_input)

    assert [edge is not None for edge in graph._edges.values()] == [True, False]
    src.send(np.array([2.0], dtype=np.float32))
    assert float(new_in.values_store[0][0]) == 2.0 and new_in.values_store[1] is None

    new_out = StaticTypeOutputPort("out", [f32])
    replace_node_output_port(src, src._output, new_out)

    assert [edge is not None for edge in graph._edges.values()] == [True, False]
    new_out.dispatch([np.array([3.0], dtype=np.float32)])
    assert float(new_in.values_store[0][0]) == 3.0 and new_in.values_store[1] is None


# --- edges ---


def test_an_edge_to_a_value_the_port_does_not_have_is_refused():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    graph.add_node(SinkNode("snk", [f32, f32]))

    with pytest.raises(ValueError, match="not connectable: src.out -> snk.in.2"):
        graph.connect_nodes("src", "out", "snk", "in.2")

    assert list(graph.get_edges()) == []


def test_an_output_of_the_graph_is_fed_as_a_whole_only():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))

    with pytest.raises(KeyError):
        graph.connect_node_to_output("src", "out", "o.0")

    assert list(graph.get_edges()) == []


def test_an_edge_from_an_input_of_the_graph_to_an_output_of_it_is_not_one_of_the_kinds():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_input_port(StaticTypeInputPort("i", [f32]))
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))

    # Each kind of edge looks its ends up as what they are: "" names no node
    with pytest.raises(KeyError):
        graph.connect_input_to_node("i", "", "o")
    with pytest.raises(KeyError):
        graph.connect_node_to_output("", "i", "o")

    assert list(graph.get_edges()) == []
    graph.inputs["i"].dispatch([np.array([1.0], dtype=np.float32)])
    assert graph.outputs["o"].current_values is None


def test_an_edge_at_a_port_that_is_gone_is_removed_as_any_other():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    graph.add_invalid_edge("src.gone", "snk.in")
    graph.add_invalid_edge("src.out", "snk.gone")

    graph.disconnect_nodes("src", "out", "snk", "gone")
    graph.disconnect_all_from_node_input("snk", "in")

    assert list(graph.get_edges()) == []
    src.send(np.array([1.0], dtype=np.float32))
    assert snk.received == []


def test_removing_a_node_removes_the_edges_at_ports_it_no_longer_has():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    graph.add_invalid_edge("src.out", "snk.gone")
    graph.add_invalid_edge("src.gone", "snk.in")

    graph.remove_node("snk")

    assert list(graph.get_edges()) == []
    # Nothing of them is left: a node of that name is connected as a new one
    again = SinkNode("snk", [f32])
    graph.add_node(again)
    graph.connect_nodes("src", "out", "snk", "in")
    src.send(np.array([1.0], dtype=np.float32))
    assert list(graph.get_edges()) == [("src.out", "snk.in")] and len(again.received) == 1


def test_an_edge_at_a_port_that_goes_keeps_its_record_and_delivers_again_when_it_is_back():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    other = SinkNode("other", [f32])
    graph.add_node(other)
    graph.connect_nodes("src", "out", "other", "in")
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))
    graph.connect_node_to_output("src", "out", "o")
    edges = list(graph.get_edges())
    persist = _EdgeWritesPersist()
    graph.set_persist(persist)
    port = other.inputs["in"]

    remove_node_input_port(other, "in")
    src.send(np.array([1.0], dtype=np.float32))

    assert [edge is not None for edge in graph._edges.values()] == [True, False, True]
    assert len(snk.received) == 1 and other.received == []

    add_node_input_port(other, port)

    # The record in its place, and the edge passed its source's latest values
    # on; nothing was written
    assert list(graph.get_edges()) == edges
    assert [edge is not None for edge in graph._edges.values()] == [True, True, True]
    assert len(other.received) == 1 and float(other.received[0][0][0]) == 1.0
    assert persist.edge_writes == 0


def test_an_invalid_edge_stays_invalid_while_it_cannot_deliver():
    f32, text = PortValueType(DataType.Float32), PortValueType(DataType.String)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    graph.add_node(SinkNode("snk", [text]))
    graph.add_invalid_edge("src.out", "snk.in")  # the types do not fit
    graph.add_invalid_edge("src.gone", "snk.in")  # no such port
    graph.add_invalid_edge("src.out", "snk.in.x")  # names no value
    snk, src = graph.get_node("snk"), graph.get_node("src")
    in_port, out_port = snk.inputs["in"], src.outputs["out"]

    remove_node_input_port(snk, "in")
    add_node_input_port(snk, in_port)
    remove_node_output_port(src, "out")
    add_node_output_port(src, out_port)

    assert [edge is not None for edge in graph._edges.values()] == [False, False, False]


def test_an_edge_that_delivers_again_is_called_as_one_connected_at_that_moment():
    """Among the edges of one source port (a port calls its subscribers in the
    order it holds them; unsubscribing moves the last one into the gap)."""
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    called: list[str] = []
    for name in ("a", "b", "c"):
        sink = SinkNode(name, [f32])
        graph.add_node(sink)
        graph.connect_nodes("src", "out", name, "in")
        sink._input.subscribe(1, lambda values, name=name: called.append(name))

    a = graph.get_node("a")
    port = a.inputs["in"]
    remove_node_input_port(a, "in")
    add_node_input_port(a, port)
    graph.get_node("src").send(np.array([1.0], dtype=np.float32))

    assert called == ["c", "b", "a"]
    assert list(graph.get_edges()) == [("src.out", "a.in"), ("src.out", "b.in"), ("src.out", "c.in")]


def test_an_edge_dropped_by_a_value_that_is_passed_on_is_left_out():
    """Edges are made to deliver again one after the other, and each passes a
    value on: what that sets off may drop one that is still to come."""
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src = SourceNode("src", f32)
    graph.add_node(src)
    first, second = SinkNode("first", [f32]), SinkNode("second", [f32])
    for sink in (first, second):
        graph.add_node(sink)
        graph.connect_nodes("src", "out", sink.name, "in")
    src.send(np.array([1.0], dtype=np.float32))
    remove_node_output_port(src, "out")
    first._input.subscribe(1, lambda values: graph.disconnect_nodes("src", "out", "second", "in"))

    add_node_output_port(src, src._output)

    assert list(graph.get_edges()) == [("src.out", "first.in")]
    assert len(first.received) == 2 and len(second.received) == 1


def test_the_edges_at_ports_a_node_does_not_have_are_dropped():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    graph.add_invalid_edge("src.gone", "snk.in")  # at a port that is there: kept
    graph.add_invalid_edge("src.out", "snk.gone")
    graph.add_invalid_edge("src.out", "snk.gone.0")
    graph.add_invalid_edge("snk.gone", "src.gone")

    graph.disconnect_all_from_missing_node_ports("snk")

    assert list(graph.get_edges()) == [("src.out", "snk.in"), ("src.gone", "snk.in")]


class _EdgeWritesPersist(MockPersist):
    def __init__(self):
        super().__init__()
        self.edge_writes = 0

    def update_edges(self, edges: dict[tuple[str, str], Edge]) -> None:
        self.edge_writes += 1


def test_a_port_that_goes_and_comes_takes_back_its_flags_and_its_edges():
    """For a node whose ports follow something outside its graph."""
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
    persist = _EdgeWritesPersist()
    graph.set_persist(persist)
    src.send(np.array([4.0], dtype=np.float32))
    snk.inputs["in"].dispatch_flags = [True, False]

    # The port goes (its edge waits, its flags are kept) and a port of that name comes
    remove_node_input_port(snk, "in")
    assert "in" not in snk.inputs
    assert [edge is not None for edge in graph._edges.values()] == [False]
    assert graph.missing_input_flags.get("snk") == {"in": [True, False]}
    back = StaticTypeInputPort("in", [f32, f32])
    add_node_input_port(snk, back)

    assert back.dispatch_flags == [True, False]
    assert graph.missing_input_flags.get("snk") is None
    assert [edge is not None for edge in graph._edges.values()] == [True]
    assert float(back.values_store[0][0]) == 4.0
    assert persist.edge_writes == 0


def test_a_port_takes_the_flags_a_loader_kept_for_it_when_it_has_as_many_values():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    snk = SinkNode("snk", [f32])
    graph.add_node(snk)
    graph.keep_missing_input_flags("snk", "more", [True, False])  # stored for a port the node does not have
    graph.keep_missing_input_flags("snk", "off", [False])  # all off: not kept, as not stored

    assert graph.missing_input_flags.get("snk") == {"more": [True, False]}
    add_node_input_port(snk, StaticTypeInputPort("off", [f32]))
    other_count = StaticTypeInputPort("more", [f32])
    add_node_input_port(snk, other_count)
    assert other_count.dispatch_flags == [False]  # another number of values: not taken, and gone
    assert graph.missing_input_flags.get("snk") is None

    graph.keep_missing_input_flags("snk", "late", [False, True])
    remove_node_input_port(snk, "more")
    late = StaticTypeInputPort("late", [f32, f32])
    add_node_input_port(snk, late)
    assert late.dispatch_flags == [False, True]


def test_a_nodes_output_port_goes_and_comes_with_its_edges():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    persist = _EdgeWritesPersist()
    graph.set_persist(persist)

    remove_node_output_port(src, "out")
    assert "out" not in src.outputs
    assert [edge is not None for edge in graph._edges.values()] == [False]
    back = StaticTypeOutputPort("out", [f32])
    add_node_output_port(src, back)

    assert [edge is not None for edge in graph._edges.values()] == [True]
    back.dispatch([np.array([5.0], dtype=np.float32)])
    assert len(snk.received) == 1
    assert persist.edge_writes == 0


# --- the graph's own ports, and its end ---


def test_a_graph_tells_the_ports_it_gets_and_loses():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    told: list[tuple[str, str]] = []
    graph.subscribe_port_added(1, lambda port: told.append(("added", port.name)))
    graph.subscribe_port_removed(1, lambda port: told.append(("removed", port.name)))

    graph.add_input_port(StaticTypeInputPort("a", [f32]))
    graph.add_output_port(StaticTypeOutputPort("b", [f32]))
    graph.remove_input_port("a")
    graph.remove_output_port("b")
    graph.remove_output_port("b")  # not there: nothing happens
    graph.unsubscribe_port_added(1)
    graph.unsubscribe_port_removed(1)
    graph.add_input_port(StaticTypeInputPort("c", [f32]))

    assert told == [("added", "a"), ("added", "b"), ("removed", "a"), ("removed", "b")]


def test_wait_finalized_waits_for_every_node():
    class SlowNode(BaseNode):
        def __init__(self, name: str, ended: list[str]):
            super().__init__(name, "Slow")
            self._ended = ended

        async def wait_finalized(self):
            await asyncio.sleep(0)
            self._ended.append(self.name)

    ended: list[str] = []
    graph = BaseNodeGraph("g", {})
    graph.add_node(SlowNode("a", ended))
    graph.add_node(SlowNode("b", ended))
    graph.add_node(SinkNode("plain", [PortValueType(DataType.Float32)]))  # nothing to wait for

    graph.finalize()
    asyncio.run(graph.wait_finalized())

    assert ended == ["a", "b"]


def test_a_node_that_fails_to_end_does_not_keep_the_others_from_ending():
    class EndNode(BaseNode):
        def __init__(self, name: str, ended: list[str], fails: bool = False):
            super().__init__(name, "End")
            self._ended, self._fails = ended, fails

        def finalize(self):
            if self._fails:
                raise RuntimeError(f"{self.name} does not finalize")
            self._ended.append(f"finalized {self.name}")

        async def wait_finalized(self):
            if self._fails:
                raise RuntimeError(f"{self.name} does not end")
            self._ended.append(f"ended {self.name}")

    ended: list[str] = []
    graph = BaseNodeGraph("g", {})
    graph.add_node(EndNode("a", ended, fails=True))
    graph.add_node(EndNode("b", ended, fails=True))
    graph.add_node(EndNode("c", ended))

    with pytest.raises(RuntimeError, match="a does not finalize"):
        graph.finalize()
    with pytest.raises(RuntimeError, match="a does not end"):
        asyncio.run(graph.wait_finalized())

    assert ended == ["finalized c", "ended c"]


def test_each_kind_of_edge_is_made_and_removed_with_its_own_function():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src, snk = SourceNode("src", f32), SinkNode("snk", [f32, f32])
    graph.add_node(src)
    graph.add_node(snk)
    graph.add_input_port(StaticTypeInputPort("i", [f32]))
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))
    persist = _EdgeWritesPersist()
    graph.set_persist(persist)
    out: list = []
    graph.outputs["o"].subscribe(1, out.append)

    graph.connect_input_to_node("i", "snk", "in.1")
    graph.connect_nodes("src", "out", "snk", "in.0")
    graph.connect_node_to_output("src", "out", "o")
    graph.inputs["i"].dispatch([np.array([1.0], dtype=np.float32)])
    src.send(np.array([2.0], dtype=np.float32))

    assert list(graph.get_edges()) == [(".i", "snk.in.1"), ("src.out", "snk.in.0"), ("src.out", ".o")]
    assert [float(v[0]) for v in snk._input.values_store] == [2.0, 1.0] and len(out) == 1

    graph.disconnect_input_to_node("i", "snk", "in.1")
    graph.disconnect_nodes("src", "out", "snk", "in.0")
    graph.disconnect_node_to_output("src", "out", "o")
    graph.inputs["i"].dispatch([np.array([3.0], dtype=np.float32)])
    src.send(np.array([4.0], dtype=np.float32))

    assert list(graph.get_edges()) == [] and len(out) == 1
    assert [float(v[0]) for v in snk._input.values_store] == [2.0, 1.0]
    assert persist.edge_writes == 6


def test_removing_the_ports_of_the_graph_and_of_a_node_removes_their_edges_valid_or_not():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src, snk = SourceNode("src", f32), SinkNode("snk", [f32, f32])
    graph.add_node(src)
    graph.add_node(snk)
    graph.add_input_port(StaticTypeInputPort("i", [f32]))
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))
    graph.connect_input_to_node("i", "snk", "in.1")
    graph.add_invalid_edge(".i", "snk.gone")
    graph.connect_node_to_output("src", "out", "o")
    graph.add_invalid_edge("src.gone", ".o")
    graph.connect_nodes("src", "out", "snk", "in.0")
    graph.add_invalid_edge("src.out", "snk.in.5")
    graph.add_invalid_edge("src.out", "snk.gone")
    persist = _EdgeWritesPersist()
    graph.set_persist(persist)

    graph.remove_input_port("i")
    graph.remove_output_port("o")
    graph.remove_output_port("o")  # not there: nothing happens
    assert list(graph.get_edges()) == [("src.out", "snk.in.0"), ("src.out", "snk.in.5"), ("src.out", "snk.gone")]

    graph.disconnect_all_from_node_output("src", "out")
    graph.disconnect_all_from_node_output("src", "out")  # nothing left: nothing written
    src.send(np.array([1.0], dtype=np.float32))
    assert list(graph.get_edges()) == [] and snk._input.values_store == [None, None]
    assert persist.edge_writes == 3


def test_an_edge_to_a_value_an_input_does_not_have_is_refused_for_each_kind():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    graph.add_node(SinkNode("snk", [f32, f32]))
    graph.add_input_port(StaticTypeInputPort("i", [f32]))

    with pytest.raises(ValueError, match="not connectable: .i -> snk.in.2"):
        graph.connect_input_to_node("i", "snk", "in.2")
    with pytest.raises(ValueError, match="not connectable: src.out -> snk.in.2"):
        graph.connect_nodes("src", "out", "snk", "in.2")
    assert list(graph.get_edges()) == []


def test_two_edges_do_not_join_the_same_two_ports():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    graph.add_node(SinkNode("snk", [f32, f32]))
    graph.add_input_port(StaticTypeInputPort("i", [f32, f32]))
    graph.connect_nodes("src", "out", "snk", "in.0")
    graph.connect_input_to_node("i", "snk", "in")

    with pytest.raises(ValueError, match="already connected: src.out -> snk.in.1"):
        graph.connect_nodes("src", "out", "snk", "in.1")
    with pytest.raises(ValueError, match="already connected: .i -> snk.in.0"):
        graph.connect_input_to_node("i", "snk", "in.0")
    assert list(graph.get_edges()) == [("src.out", "snk.in.0"), (".i", "snk.in")]


def test_an_edge_to_an_output_of_the_graph_checks_the_types_and_passes_the_latest_value():
    f32, text = PortValueType(DataType.Float32), PortValueType(DataType.String)
    graph = BaseNodeGraph("g", {})
    src = SourceNode("src", f32)
    graph.add_node(src)
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))
    graph.add_output_port(StaticTypeOutputPort("words", [text]))
    src.send(np.array([3.0], dtype=np.float32))

    with pytest.raises(ValueError, match="not connectable: src.out -> .words"):
        graph.connect_node_to_output("src", "out", "words")
    graph.connect_node_to_output("src", "out", "o")

    assert list(graph.get_edges()) == [("src.out", ".o")]
    assert float(graph.outputs["o"].current_values[0][0]) == 3.0  # passed on when the edge was made


def test_an_invalid_edge_into_a_value_of_an_output_of_the_graph_stays_invalid():
    """(An output of the graph is fed as a whole only.)"""
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))
    graph.add_invalid_edge("src.out", ".o.0")
    src = graph.get_node("src")

    remove_node_output_port(src, "out")
    add_node_output_port(src, src._output)

    assert [edge is not None for edge in graph._edges.values()] == [False]


def test_a_port_of_the_graph_that_is_removed_takes_its_edges_and_can_be_connected_again():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src, snk = SourceNode("src", f32), SinkNode("snk", [f32, f32])
    graph.add_node(src)
    graph.add_node(snk)
    graph.add_input_port(StaticTypeInputPort("i", [f32]))
    graph.add_output_port(StaticTypeOutputPort("o", [f32]))
    graph.connect_input_to_node("i", "snk", "in.1")
    graph.connect_node_to_output("src", "out", "o")
    removed_output = graph.outputs["o"]
    reached: list = []
    removed_output.subscribe(1, reached.append)

    graph.remove_input_port("i")
    graph.remove_output_port("o")
    src.send(np.array([1.0], dtype=np.float32))
    assert reached == []  # the removed output is not fed any more

    graph.add_input_port(StaticTypeInputPort("i", [f32]))
    graph.connect_input_to_node("i", "snk", "in.1")
    graph.disconnect_all_from_node_input("snk", "in")
    assert list(graph.get_edges()) == []


def test_reconnecting_the_edges_of_an_output_goes_through_all_of_them_whatever_a_value_sets_off():
    """An edge made valid passes a value on; what that sets off may drop an
    edge of the same port that was gone through already."""
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src = SourceNode("src", f32)
    graph.add_node(src)
    sinks = [SinkNode(name, [f32]) for name in ("first", "second", "third")]
    for sink in sinks:
        graph.add_node(sink)
        graph.connect_nodes("src", "out", sink.name, "in")
    src.send(np.array([1.0], dtype=np.float32))
    remove_node_output_port(src, "out")
    # The first one, once it delivers again, drops its own edge
    sinks[0]._input.subscribe(1, lambda values: graph.disconnect_nodes("src", "out", "first", "in"))

    add_node_output_port(src, src._output)

    assert list(graph.get_edges()) == [("src.out", "second.in"), ("src.out", "third.in")]
    assert [edge is not None for edge in graph._edges.values()] == [True, True]


def test_an_edge_into_a_value_a_port_gets_when_it_widens_delivers():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    src, snk = SourceNode("src", f32), SinkNode("snk", [f32])
    graph.add_node(src)
    graph.add_node(snk)
    graph.add_invalid_edge("src.out", "snk.in.1")  # the port has one value

    wider = StaticTypeInputPort("in", [f32, f32])
    replace_node_input_port(snk, snk._input, wider, snk._on_input)

    assert [edge is not None for edge in graph._edges.values()] == [True]
    src.send(np.array([2.0], dtype=np.float32))
    assert float(wider.values_store[1][0]) == 2.0


def test_removing_the_edges_of_a_node_input_removes_one_into_a_value_it_does_not_have():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
    graph.add_invalid_edge("src.out", "snk.in.5")

    graph.disconnect_all_from_node_input("snk", "in")

    assert list(graph.get_edges()) == []


# --- what a graph keeps for ports a node does not have ---


class LoopNode(BaseNode):
    """Node with an output and a two-value input, for edges from a node to itself."""

    def __init__(self, name: str):
        super().__init__(name, "Loop")
        f32 = PortValueType(DataType.Float32)
        self.outputs["out"] = StaticTypeOutputPort("out", [f32])
        self.inputs["in"] = StaticTypeInputPort("in", [f32, f32])


def test_removing_a_node_removes_every_edge_kept_at_ports_it_does_not_have():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
    # As a loader keeps edges it cannot make
    graph.add_invalid_edge("snk.gone", "src.nowhere")  # neither port is there
    graph.add_invalid_edge("src.out", "snk.in.5")  # a value the port does not have
    graph.add_invalid_edge("src.out", "snk.in.x")  # a value that is no number
    graph.add_invalid_edge("src.out", "snk.in.0.1")  # one dot too many
    graph.add_invalid_edge("Missing.out", "snk.in")  # from a node that is not there
    graph.add_invalid_edge("foo", "snk.in")  # a key with no node: kept, nothing raises
    graph.add_invalid_edge("src.out", "bar")

    graph.remove_node("snk")

    assert list(graph.get_edges()) == [("src.out", "bar")]
    graph.remove_node("src")
    assert list(graph.get_edges()) == []


def test_an_edge_from_a_node_to_itself_is_removed_once_whichever_of_its_ports_are_there():
    graph = BaseNodeGraph("g", {})
    graph.add_node(LoopNode("A"))
    graph.connect_nodes("A", "out", "A", "in.0")  # both ports there
    graph.add_invalid_edge("A.gone", "A.in.1")  # the source port is not there
    graph.add_invalid_edge("A.gone", "A.gone2")  # neither is

    graph.remove_node("A")

    assert list(graph.get_edges()) == []


def test_edges_at_a_port_that_went_and_came_back_are_removed_once_with_the_node():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    port = snk.inputs["in"]
    remove_node_input_port(snk, "in")
    add_node_input_port(snk, port)
    remove_node_output_port(src, "out")
    add_node_output_port(src, src._output)
    # A port the node takes back by itself, past the graph: what the graph kept looks stale
    graph.add_invalid_edge("src.gone", "snk.in")
    src.outputs["gone"] = StaticTypeOutputPort("gone", [f32])

    graph.remove_node("snk")

    assert list(graph.get_edges()) == []


def test_an_edge_whose_source_is_gone_goes_with_the_node_after_its_port_got_fewer_values():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    snk = SinkNode("snk", [f32, f32])
    graph.add_node(snk)
    graph.add_invalid_edge("Gone.out", "snk.in.1")  # its source is not there

    replace_node_input_port(snk, snk._input, StaticTypeInputPort("in", [f32]), snk._on_input)
    graph.remove_node("snk")

    assert list(graph.get_edges()) == []


def test_an_edge_into_a_value_the_port_no_longer_has_goes_with_the_node():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.1")

    replace_node_input_port(snk, snk._input, StaticTypeInputPort("in", [f32]), snk._on_input)
    graph.remove_node("snk")

    assert list(graph.get_edges()) == []


def test_a_node_that_takes_its_port_away_takes_the_ports_edges_and_kept_flags():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
    graph.add_invalid_edge("src.out", "snk.in.4")
    graph.add_invalid_edge("src.out", "snk.other")
    graph.keep_missing_input_flags("snk", "other", [True])

    graph.disconnect_all_from_node_input("snk", "in")
    graph.disconnect_all_from_node_input("snk", "other")  # a port the node does not have

    assert list(graph.get_edges()) == []
    assert graph.missing_input_flags.get("snk") is None


def test_a_value_number_is_written_as_a_number_is():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    graph.add_node(SinkNode("snk", [f32, f32]))

    for value_name in ("in.01", "in.-1", "in.+1", "in. 1"):
        with pytest.raises(ValueError, match="Invalid port index"):
            graph.connect_nodes("src", "out", "snk", value_name)
    graph.connect_nodes("src", "out", "snk", "in.1")

    # A port with very many values: its high numbers are read the same way
    graph.add_node(SinkNode("wide", [f32] * 301))
    with pytest.raises(ValueError, match="Invalid port index"):
        graph.connect_nodes("src", "out", "wide", "in.0300")
    with pytest.raises(ValueError, match="Invalid port index"):
        graph.connect_nodes("src", "out", "wide", "in.-300")
    graph.connect_nodes("src", "out", "wide", "in.300")

    assert list(graph.get_edges()) == [("src.out", "snk.in.1"), ("src.out", "wide.in.300")]


def test_an_edge_from_a_node_to_itself_is_removed_once_when_nothing_was_kept_for_it():
    graph = BaseNodeGraph("g", {})
    graph.add_node(LoopNode("A"))
    graph.connect_nodes("A", "out", "A", "in.0")

    graph.remove_node("A")

    assert list(graph.get_edges()) == []


def test_a_new_node_under_the_name_of_a_removed_one_takes_nothing_kept_for_it():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SinkNode("snk", [f32]))
    graph.keep_missing_input_flags("snk", "more", [True])
    graph.add_invalid_edge("src.out", "snk.more")

    graph.remove_node("snk")
    again = SinkNode("snk", [f32])
    graph.add_node(again)
    more = StaticTypeInputPort("more", [f32])
    add_node_input_port(again, more)

    assert more.dispatch_flags == [False] and list(graph.get_edges()) == []
    assert graph.missing_input_flags.get("snk") is None


def test_keys_that_name_no_value_of_a_port_that_came_back_go_with_the_node():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
    # As a loader keeps them: written as no value is, or beyond the port's values
    for value_name in ("in.01", "in.x", "in.0.1", "in.5"):
        graph.add_invalid_edge("src.out", f"snk.{value_name}")
    port = snk.inputs["in"]
    remove_node_input_port(snk, "in")
    add_node_input_port(snk, port)  # in.0 delivers again; the others still name no value it has

    graph.remove_node("snk")

    assert list(graph.get_edges()) == []


class SameNameNode(BaseNode):
    """Node with an input and an output of the same name."""

    def __init__(self, name: str):
        super().__init__(name, "SameName")
        f32 = PortValueType(DataType.Float32)
        self.inputs["x"] = StaticTypeInputPort("x", [f32])
        self.outputs["x"] = StaticTypeOutputPort("x", [f32])


def test_an_input_and_an_output_of_one_name_are_kept_apart():
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    graph.add_node(SourceNode("src", f32))
    node = SameNameNode("n")
    graph.add_node(node)
    snk = SinkNode("snk", [f32])
    graph.add_node(snk)
    graph.connect_nodes("src", "out", "n", "x")
    graph.connect_nodes("n", "x", "snk", "in")
    output = node.outputs["x"]
    remove_node_input_port(node, "x")
    remove_node_output_port(node, "x")

    add_node_output_port(node, output)  # only the output comes back
    output.dispatch([np.array([1.0], dtype=np.float32)])
    graph.remove_node("n")

    assert len(snk.received) == 1
    assert list(graph.get_edges()) == []


def test_a_key_kept_at_a_value_the_port_has_finds_its_edge_once():
    f32 = PortValueType(DataType.Float32)
    for take_away in ("port", "node"):
        graph, src, snk = _make_graph_with_edge(f32, [f32, f32], target_port_value_name="in.0")
        graph.add_node(SourceNode("vec", name_to_port_value_type("f32[3]")))
        with pytest.raises(ValueError):
            graph.connect_nodes("vec", "out", "snk", "in.1")
        graph.add_invalid_edge("vec.out", "snk.in.1")  # the types do not fit: kept as a loader keeps it

        if take_away == "port":
            graph.disconnect_all_from_node_input("snk", "in")
        else:
            graph.remove_node("snk")

        assert list(graph.get_edges()) == []



# --- a node that assigns its port tables itself: the graph looks again when it reports ---


class _OwnPortsNode(BaseNode):
    """One input and one output per name, assigned to ``inputs`` / ``outputs``
    directly. A port whose name stays is the same port, unless ``value_type``
    is given: then every port is a new one."""

    def __init__(self, name: str):
        super().__init__(name, "OwnPorts")
        self.value_type = PortValueType(DataType.Float32)
        self.received: list = []
        self.set_names(["a", "b"])

    def _make_input(self, port_name: str):
        port = StaticTypeInputPort(port_name, [self.value_type])
        port.subscribe(
            id(self),
            lambda values, port_name=port_name: self.received.append((port_name, float(values[0][0]))),
        )
        return port

    def set_names(self, names, value_type=None, report="node"):
        old_inputs, old_outputs = ({}, {}) if value_type is not None else (self.inputs, self.outputs)
        if value_type is not None:
            self.value_type = value_type
        self.inputs = {n: old_inputs[n] if n in old_inputs else self._make_input(n) for n in names}
        self.outputs = {
            n: old_outputs[n] if n in old_outputs else StaticTypeOutputPort(n, [self.value_type]) for n in names
        }
        if self.parent_graph is not None:
            if report == "node":
                self.parent_graph.notify_node_updated(self)
            elif report == "properties":
                self.parent_graph.notify_properties_changed(self)


def _f32(value: float):
    return np.array([value], dtype=np.float32)


def _valid(graph: BaseNodeGraph):
    return {key: edge is not None for key, edge in graph._edges.items()}


def _own_ports_graph():
    """xa.out -> n.a, xb.out -> n.b, n.a -> sa.in, n.b -> sb.in"""
    f32 = PortValueType(DataType.Float32)
    graph = BaseNodeGraph("g", {})
    nodes = (SourceNode("xa", f32), SourceNode("xb", f32), _OwnPortsNode("n"), SinkNode("sa", [f32]), SinkNode("sb", [f32]))
    for node in nodes:
        graph.add_node(node)
    graph.connect_nodes("xa", "out", "n", "a")
    graph.connect_nodes("xb", "out", "n", "b")
    graph.connect_nodes("n", "a", "sa", "in")
    graph.connect_nodes("n", "b", "sb", "in")
    return (graph, *nodes)


IN_A, IN_B, OUT_A, OUT_B = ("xa.out", "n.a"), ("xb.out", "n.b"), ("n.a", "sa.in"), ("n.b", "sb.in")


@pytest.mark.parametrize("report", ["node", "properties"])
def test_an_output_a_node_takes_out_of_its_table_keeps_its_edges_and_delivers_when_it_is_back(report):
    graph, _, _, node, sink_a, sink_b = _own_ports_graph()
    persist = _EdgeWritesPersist()
    graph.set_persist(persist)
    edges = list(graph.get_edges())
    old_b = node.outputs["b"]

    node.set_names(["a"], report=report)

    # The edge of the port that went is kept as an invalid edge; the port
    # itself delivers nowhere any more
    assert _valid(graph) == {IN_A: True, IN_B: False, OUT_A: True, OUT_B: False}
    old_b.dispatch([_f32(1.0)])
    node.outputs["a"].dispatch([_f32(2.0)])
    assert sink_b.received == [] and len(sink_a.received) == 1

    node.set_names(["a", "b"], report=report)

    # A new port of that name: the edge is on it and delivers
    assert node.outputs["b"] is not old_b
    assert list(graph.get_edges()) == edges and all(_valid(graph).values())
    delivery = graph._edges[OUT_B]
    assert delivery is not None and delivery.source is node.outputs["b"]
    node.outputs["b"].dispatch([_f32(3.0)])
    assert len(sink_b.received) == 1 and float(sink_b.received[0][0][0]) == 3.0
    assert persist.edge_writes == 0  # (a definition stores the ends only)


@pytest.mark.parametrize("report", ["node", "properties"])
def test_an_input_a_node_takes_out_of_its_table_keeps_its_edges_and_is_fed_when_it_is_back(report):
    graph, source_a, source_b, node, _, _ = _own_ports_graph()
    old_b = node.inputs["b"]

    node.set_names(["a"], report=report)

    # Nothing reaches the port that went (the edge's callback is off its source)
    assert _valid(graph) == {IN_A: True, IN_B: False, OUT_A: True, OUT_B: False}
    source_b.send(_f32(1.0))
    source_a.send(_f32(5.0))
    assert node.received == [("a", 5.0)]

    node.set_names(["a", "b"], report=report)

    # A new port of that name: the edge feeds it, and passed its source's latest value on
    assert node.inputs["b"] is not old_b and all(_valid(graph).values())
    delivery = graph._edges[IN_B]
    assert delivery is not None and delivery.port is node.inputs["b"]
    assert node.received == [("a", 5.0), ("b", 1.0)]
    source_b.send(_f32(2.0))
    assert node.received[-1] == ("b", 2.0)


def test_a_port_that_is_back_with_types_that_do_not_fit_leaves_its_edges_invalid():
    f32, f64, i32 = (PortValueType(t) for t in (DataType.Float32, DataType.Float64, DataType.Int32))
    graph, source_a, source_b, node, sink_a, sink_b = _own_ports_graph()

    # Outputs f64 into f32 inputs (narrowing), inputs f64 from f32 outputs (fits)
    node.set_names(["a"])
    node.set_names(["a", "b"], value_type=f64)
    assert _valid(graph) == {IN_A: True, IN_B: True, OUT_A: False, OUT_B: False}
    node.outputs["b"].dispatch([np.array([1.0])])
    assert sink_b.received == []

    # Inputs i32 from f32 outputs (does not fit), outputs i32 into f32 inputs (does not fit)
    node.set_names(["a"])
    node.set_names(["a", "b"], value_type=i32)
    assert not any(_valid(graph).values())
    source_b.send(_f32(1.0))
    assert node.received == []

    # The types fit again: every edge delivers, into and from the ports the node has now
    node.set_names(["a", "b"], value_type=f32)
    assert all(_valid(graph).values())
    source_b.send(_f32(2.0))
    node.outputs["b"].dispatch([_f32(3.0)])
    assert node.received[-1] == ("b", 2.0) and float(sink_b.received[-1][0][0]) == 3.0
    out_a, in_a = graph._edges[OUT_A], graph._edges[IN_A]
    assert out_a is not None and out_a.source is node.outputs["a"]
    assert in_a is not None and in_a.port is node.inputs["a"]


@pytest.mark.parametrize("report", ["node", "properties", None])
def test_removing_a_node_that_took_ports_out_of_its_tables_leaves_no_edge(report):
    graph, source_a, source_b, node, _, _ = _own_ports_graph()
    node.set_names(["a"], report=report)  # (None: the graph was not told)

    graph.remove_node("n")

    assert list(graph.get_edges()) == []
    assert not any(graph._source_port_to_edges.values()) and not any(graph._target_port_to_edges.values())
    assert "n" not in graph._seen_ports and "n" not in graph._missing_port_keys
    source_b.send(_f32(1.0))
    assert node.received == []


def test_ports_taken_and_given_with_the_functions_are_not_handled_again_when_the_node_reports():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])
    key = ("src.out", "snk.in")
    out_port, in_port = src.outputs["out"], snk.inputs["in"]

    remove_node_output_port(src, "out")
    graph.notify_node_updated(src)
    assert _valid(graph) == {key: False}
    add_node_output_port(src, out_port)
    graph.notify_properties_changed(src)
    assert _valid(graph) == {key: True}
    src.send(_f32(4.0))
    assert len(snk.received) == 1

    remove_node_input_port(snk, "in")
    graph.notify_node_updated(snk)
    assert _valid(graph) == {key: False}
    add_node_input_port(snk, in_port)  # (passes the latest value on, once)
    graph.notify_node_updated(snk)
    assert _valid(graph) == {key: True} and len(snk.received) == 2
    src.send(_f32(5.0))
    assert len(snk.received) == 3


def test_a_node_that_drops_the_edges_of_a_port_it_exchanges_has_none_when_it_reports():
    f32 = PortValueType(DataType.Float32)
    graph, src, snk = _make_graph_with_edge(f32, [f32])

    graph.disconnect_all_from_node_output("src", "out")
    src.outputs["out"] = StaticTypeOutputPort("out", [f32])
    graph.notify_node_updated(src)

    assert list(graph.get_edges()) == []
    src.outputs["out"].dispatch([_f32(1.0)])
    assert snk.received == []


def test_a_port_exchanged_under_its_name_takes_the_edges_that_fit():
    graph, source_a, _, node, sink_a, _ = _own_ports_graph()
    old_out, old_in = node.outputs["a"], node.inputs["a"]

    node.set_names(["a", "b"], value_type=PortValueType(DataType.Float32))

    assert all(_valid(graph).values())
    assert node.outputs["a"] is not old_out and node.inputs["a"] is not old_in
    old_out.dispatch([_f32(1.0)])
    assert sink_a.received == []
    node.outputs["a"].dispatch([_f32(2.0)])
    source_a.send(_f32(3.0))
    assert len(sink_a.received) == 1 and node.received == [("a", 3.0)]


def test_a_graph_tells_when_its_hidden_mark_changes():
    graph = BaseNodeGraph("g", {})
    calls = []
    assert graph.hidden is False

    graph.subscribe_hidden_changed(1, lambda hidden: calls.append((hidden, graph.hidden)))
    graph.set_hidden(True)
    assert calls == [(True, True)]  # called before set_hidden returns, the mark already changed
    graph.set_hidden(True)
    assert len(calls) == 1  # (the mark did not change)

    graph.unsubscribe_hidden_changed(1)
    graph.unsubscribe_hidden_changed(1)  # (not registered: ignored)
    graph.set_hidden(False)
    assert graph.hidden is False and len(calls) == 1
