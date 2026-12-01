from pathlib import Path

import numpy as np
import pytest

from nonoha_core.node import BaseNode, BaseNodeFlow, BaseNodeGraph, NodeGraphPersist
from nonoha_core.node_registry import NodeRegistry
from nonoha_core.nodes import register_nodes
from nonoha_core.nodes.graph_nodes import (
    GraphLoadedNode,
    GraphPropertiesChangedNode,
    GraphProxyNode,
)
from nonoha_core.port import StaticTypeInputPort, StaticTypeOutputPort
from nonoha_core.data_type import DataType, PortValueType


def _proxied_inputs(proxy: GraphProxyNode) -> set[str]:
    """The inputs that mirror the target graph (the proxy's own `@graph_name` port aside)."""
    assert "@graph_name" in proxy.inputs
    return {name for name in proxy.inputs if not name.startswith("@")}


class DoubleNode(BaseNode):
    """Test node that doubles its input."""

    def __init__(self, name: str):
        super().__init__(name, "Double")
        value_types = [PortValueType(DataType.Float64)]
        input_port = StaticTypeInputPort("value", value_types)
        input_port.subscribe(id(self), self._on_value)
        self.inputs["value"] = input_port
        self._output = StaticTypeOutputPort("result", value_types)
        self.outputs["result"] = self._output

    def _on_value(self, values):
        self._output.dispatch([values[0] * 2.0])


class FlushingGraph(BaseNodeGraph):
    """Graph whose flush_outputs fires the flush subscribers (as a host's graph does)."""

    def flush_outputs(self):
        for callback in list(self._flush_outputs_callbacks.values()):
            callback()


def make_target_graph(name: str, graph_cls=BaseNodeGraph) -> BaseNodeGraph:
    """Graph with input "in" -> DoubleNode -> output "out"."""
    graph = graph_cls(name, {})
    graph.add_node(DoubleNode("Double_1"))
    value_types = [PortValueType(DataType.Float64)]
    graph.add_input_port(StaticTypeInputPort("in", value_types))
    graph.add_output_port(StaticTypeOutputPort("out", value_types))
    graph.connect_input_to_node("in", "Double_1", "value")
    graph.connect_node_to_output("Double_1", "result", "out")
    return graph


def make_proxy_setup(graph_cls=BaseNodeGraph):
    """Flow with a target graph and a main graph holding a proxy of it.

    Emulates loader order: parent_flow is set on the main graph before it
    is added to the flow, and the proxy is given its target via set_properties.
    """
    flow = BaseNodeFlow()
    target = make_target_graph("target", graph_cls)
    flow.add_graph(target)

    main = graph_cls("main", {})
    main.set_parent_flow(flow)
    proxy = GraphProxyNode("proxy_1")
    main.add_node(proxy)
    proxy.set_properties({"graph_name": "target"})
    flow.add_graph(main)
    return flow, target, main, proxy


def test_registry_registration_without_flow():
    registry = NodeRegistry()
    registry.register_node("GraphProxy", GraphProxyNode)

    node = registry.create_node("GraphProxy", "proxy_1")

    assert node.properties["graph_name"] == ""
    assert _proxied_inputs(node) == set()
    assert node.outputs == {}


def test_register_nodes_has_no_duplicates():
    registry = NodeRegistry()
    register_nodes(registry)  # raises on duplicate registration

    for type_name in ["GraphProxy", "GraphPropertiesChanged", "GraphLoaded"]:
        assert registry.create_node(type_name, f"{type_name}_1") is not None


def test_proxy_mirrors_target_ports():
    _, target, _, proxy = make_proxy_setup()

    assert _proxied_inputs(proxy) == {"in"}
    assert set(proxy.outputs.keys()) == {"out"}
    assert proxy.inputs["in"].value_type_list == target.inputs["in"].value_type_list
    assert proxy.outputs["out"].value_type_list == target.outputs["out"].value_type_list


def test_proxy_forwards_input_to_target_and_back():
    _, _, _, proxy = make_proxy_setup()
    received: list[list] = []
    proxy.outputs["out"].subscribe(1, lambda values: received.append(values))

    proxy.inputs["in"].dispatch([np.array([2.0], dtype=np.float64)])

    assert len(received) == 1
    np.testing.assert_array_equal(received[0][0], np.array([4.0]))


def test_proxy_takes_the_ports_of_another_target():
    flow, _, _, proxy = make_proxy_setup()
    flow.add_graph(_ported_graph("other", ["x"], ["y"]))

    proxy.set_properties({"graph_name": "other"})

    assert _proxied_inputs(proxy) == {"x"}
    assert set(proxy.outputs.keys()) == {"y"}


def _ported_graph(name: str, inputs: list[str], outputs: list[str]) -> BaseNodeGraph:
    """Graph with the given ports (f64), in the given order."""
    graph = BaseNodeGraph(name, {})
    value_types = [PortValueType(DataType.Float64)]
    for port in inputs:
        graph.add_input_port(StaticTypeInputPort(port, value_types))
    for port in outputs:
        graph.add_output_port(StaticTypeOutputPort(port, value_types))
    return graph


def test_proxy_ports_are_in_the_target_graphs_order():
    """A client shows the proxy's ports in the order it lists them, so the
    order is the target graph's: not a set's, which changes with every run
    (twelve names come out in the given order by chance once in 12!)."""
    inputs = ["frame", "start", "demand", "scene", "ai_json", "gain", "rate", "mode", "seed", "level", "hold", "bias"]
    outputs = ["audio", "primed", "trigger", "summary", "energy", "onsets", "vectors", "count", "beta", "freqs", "psd", "notes"]
    flow = BaseNodeFlow()
    flow.add_graph(_ported_graph("target", inputs, outputs))
    main = BaseNodeGraph("main", {})
    main.set_parent_flow(flow)
    proxy = GraphProxyNode("proxy_1")
    main.add_node(proxy)

    proxy.set_properties({"graph_name": "target"})

    assert list(proxy.inputs) == ["@graph_name", *inputs]
    assert list(proxy.outputs) == outputs


def test_proxy_ports_follow_another_target():
    """Given a graph with more ports as its target, the proxy lists them in
    that graph's order (as a fresh start would), and a port both graphs have
    keeps its connections."""
    flow, _, main, proxy = make_proxy_setup()  # of "target": in -> out
    value_types = [PortValueType(DataType.Float64)]
    main.add_input_port(StaticTypeInputPort("a", value_types))
    main.add_output_port(StaticTypeOutputPort("b", value_types))
    main.connect_input_to_node("a", "proxy_1", "in")
    main.connect_node_to_output("proxy_1", "out", "b")

    wide = _ported_graph("wide", ["first", "in", "last"], ["before", "out", "after"])
    flow.add_graph(wide)
    received_in: list[list] = []
    wide.inputs["in"].subscribe(1, lambda values: received_in.append(values))
    received_b: list[list] = []
    main.outputs["b"].subscribe(1, lambda values: received_b.append(values))

    proxy.set_properties({"graph_name": "wide"})

    assert list(proxy.inputs) == ["@graph_name", "first", "in", "last"]
    assert list(proxy.outputs) == ["before", "out", "after"]
    main.inputs["a"].dispatch([np.array([5.0], dtype=np.float64)])
    assert len(received_in) == 1
    wide.outputs["out"].dispatch([np.array([7.0], dtype=np.float64)])
    assert len(received_b) == 1
    np.testing.assert_array_equal(received_b[0][0], np.array([7.0]))


def test_proxy_flush_chain_with_flushing_host():
    _, _, main, proxy = make_proxy_setup(graph_cls=FlushingGraph)
    flush_count = 0

    def on_flush():
        nonlocal flush_count
        flush_count += 1

    main.subscribe_flush_outputs(1, on_flush)

    proxy.inputs["in"].dispatch([np.array([2.0], dtype=np.float64)])

    assert flush_count >= 1


def test_proxy_data_flows_even_without_flush_firing():
    # Plain BaseNodeGraph: flush_outputs is a no-op hook, data still flows
    _, _, main, proxy = make_proxy_setup()
    flush_count = 0

    def on_flush():
        nonlocal flush_count
        flush_count += 1

    main.subscribe_flush_outputs(1, on_flush)
    received: list[list] = []
    proxy.outputs["out"].subscribe(1, lambda values: received.append(values))

    proxy.inputs["in"].dispatch([np.array([5.0], dtype=np.float64)])

    assert flush_count == 0
    np.testing.assert_array_equal(received[0][0], np.array([10.0]))


def test_proxy_finalize_unsubscribes_from_target():
    _, target, main, proxy = make_proxy_setup(graph_cls=FlushingGraph)
    flushes: list[int] = []
    main.subscribe_flush_outputs(1, lambda: flushes.append(1))

    proxy._do_finalize()

    received: list[list] = []
    proxy.outputs["out"].subscribe(1, lambda values: received.append(values))
    target.inputs["in"].dispatch([np.array([1.0], dtype=np.float64)])
    target.flush_outputs()
    target.add_input_port(StaticTypeInputPort("more", [PortValueType(DataType.Float64)]))
    assert received == [] and flushes == []
    assert _proxied_inputs(proxy) == {"in"}  # the target's ports are not followed any more


def test_graph_loaded_node_fires_on_notify():
    graph = BaseNodeGraph("g", {})
    node = GraphLoadedNode("loaded_1")
    graph.add_node(node)
    received: list[list] = []
    node.outputs["loaded"].subscribe(1, lambda values: received.append(values))

    graph.notify_graph_loaded()

    assert len(received) == 1
    assert bool(received[0][0][0]) is True


def test_graph_properties_changed_node_emits_selected():
    graph = BaseNodeGraph("g", {"foo": 1})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo", "value_type_list": "i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    graph.set_properties({"foo": 5})

    assert len(received) == 1
    np.testing.assert_array_equal(received[0][0], np.array([5], dtype=np.int32))


def test_graph_properties_changed_node_ignores_unrelated_change():
    graph = BaseNodeGraph("g", {"foo": 1, "bar": 2})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo", "value_type_list": "i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    graph.set_properties({"bar": 10})

    assert received == []


def test_graph_properties_changed_node_fallback_fills_unchanged_selected_key():
    graph = BaseNodeGraph("g", {"foo": 1, "bar": 2})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo,bar", "value_type_list": "i32,i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    graph.set_properties({"bar": 10})

    assert len(received) == 1
    np.testing.assert_array_equal(received[0][0], np.array([1], dtype=np.int32))
    np.testing.assert_array_equal(received[0][1], np.array([10], dtype=np.int32))


class _FlushCountingGraph(BaseNodeGraph):
    def __init__(self, name, properties):
        super().__init__(name, properties)
        self.flush_count = 0

    def flush_outputs(self):
        self.flush_count += 1


def test_graph_properties_changed_node_does_not_flush():
    # Configuration-path emissions are committed by the set_properties /
    # activate caller, never by the node (see BaseNodeGraph.flush_outputs).
    graph = _FlushCountingGraph("g", {"foo": 1})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo", "value_type_list": "i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    node._do_activate()
    graph.set_properties({"foo": 5})

    assert len(received) == 2
    assert graph.flush_count == 0


def test_graph_properties_changed_node_activate_emits_snapshot():
    graph = BaseNodeGraph("g", {"foo": 7})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo", "value_type_list": "i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    node._do_activate()

    assert len(received) == 1
    np.testing.assert_array_equal(received[0][0], np.array([7], dtype=np.int32))


def test_graph_properties_changed_node_activate_skips_when_already_emitted():
    graph = BaseNodeGraph("g", {"foo": 1})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo", "value_type_list": "i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    graph.set_properties({"foo": 5})
    node._do_activate()

    assert len(received) == 1
    np.testing.assert_array_equal(received[0][0], np.array([5], dtype=np.int32))


def test_graph_properties_changed_node_engine_load_order_single_emission():
    # Engine loader order: add nodes -> node.set_properties -> graph
    # set_properties with the full persisted dict -> activate.
    graph = BaseNodeGraph("g", {"foo": 3})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo", "value_type_list": "i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    graph.set_properties({"foo": 3})
    node._do_activate()

    assert len(received) == 1
    np.testing.assert_array_equal(received[0][0], np.array([3], dtype=np.int32))


def test_graph_properties_changed_node_activate_with_no_matching_keys_emits_nothing_and_warns(
    caplog,
):
    graph = BaseNodeGraph("g", {})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    with caplog.at_level("WARNING"):
        node.set_properties({"selector": "foo", "value_type_list": "i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    node._do_activate()

    assert received == []
    assert any("foo" in record.message for record in caplog.records)


def test_graph_properties_changed_node_missing_selector_key_warns_once(caplog):
    graph = BaseNodeGraph("g", {"foo": 1})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    with caplog.at_level("WARNING"):
        node.set_properties({"selector": "foo,missing", "value_type_list": "i32,i32"})
        received: list[list] = []
        node.outputs["properties"].subscribe(1, lambda values: received.append(values))

        graph.set_properties({"foo": 5})
        graph.set_properties({"foo": 6})

    assert len(received) == 2
    for values in received:
        np.testing.assert_array_equal(values[1], np.array([], dtype=np.int32))
    np.testing.assert_array_equal(received[0][0], np.array([5], dtype=np.int32))
    np.testing.assert_array_equal(received[1][0], np.array([6], dtype=np.int32))
    warnings = [r for r in caplog.records if "missing" in r.message]
    assert len(warnings) == 1


def test_graph_properties_changed_node_uncastable_value_emits_empty_and_warns(
    caplog,
):
    # Domain errors are handled inside the callback (graph set_properties
    # callbacks must not raise): a value that cannot be represented in the
    # selected type becomes an empty slot; other slots still deliver.
    graph = BaseNodeGraph("g", {"foo": "abc", "bar": 2})
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties({"selector": "foo,bar", "value_type_list": "i32,i32"})
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    with caplog.at_level("WARNING"):
        graph.set_properties({"foo": "xyz"})
        graph.set_properties({"foo": "uvw"})

    assert len(received) == 2
    for values in received:
        np.testing.assert_array_equal(values[0], np.array([], dtype=np.int32))
        np.testing.assert_array_equal(values[1], np.array([2], dtype=np.int32))
    assert graph.properties["foo"] == "uvw"
    warnings = [r for r in caplog.records if "cannot represent" in r.message]
    assert len(warnings) == 1


def test_graph_properties_changed_node_emits_all_property_types():
    properties = {
        "p_i8": -1,
        "p_u8": 2,
        "p_i16": -3,
        "p_u16": 4,
        "p_i32": -5,
        "p_u32": 6,
        "p_i64": -7,
        "p_u64": 8,
        "p_f32": 1.5,
        "p_f64": 2.5,
        "p_bool": True,
        "p_str": "hello",
    }
    type_names = ["i8", "u8", "i16", "u16", "i32", "u32", "i64", "u64",
                  "f32", "f64", "bool", "str"]
    graph = BaseNodeGraph("g", dict(properties))
    node = GraphPropertiesChangedNode("props_1")
    graph.add_node(node)
    node.set_properties(
        {
            "selector": ",".join(properties),
            "value_type_list": ",".join(type_names),
        }
    )
    received: list[list] = []
    node.outputs["properties"].subscribe(1, lambda values: received.append(values))

    graph.set_properties(dict(properties))

    assert len(received) == 1
    expected_dtypes = [np.int8, np.uint8, np.int16, np.uint16, np.int32,
                       np.uint32, np.int64, np.uint64, np.float32, np.float64,
                       np.bool_]
    for value, dtype, prop_value in zip(
        received[0], expected_dtypes, list(properties.values())[:11]
    ):
        assert value.dtype == dtype
        assert value.shape == (1,)
        assert value[0] == prop_value
    assert str(received[0][11][0]) == "hello"


# -- the proxy as the connection between two graphs --------------------------------------


class SendNode(BaseNode):
    """Test node with one output it sends on when told to."""

    def __init__(self, name: str):
        super().__init__(name, "Send")
        self._output = StaticTypeOutputPort("out", [PortValueType(DataType.Float64)])
        self.outputs["out"] = self._output

    def send(self, value: float):
        self._output.dispatch([np.array([value])])


class KeepNode(BaseNode):
    """Test node that keeps what its input receives (``fails``: it raises instead)."""

    def __init__(self, name: str):
        super().__init__(name, "Keep")
        self.kept: list[float] = []
        self.fails = False
        port = StaticTypeInputPort("in", [PortValueType(DataType.Float64)])
        port.subscribe(id(self), self._on_input)
        self.inputs["in"] = port

    def _on_input(self, values):
        if self.fails:
            raise RuntimeError(f"{self.name} fails")
        self.kept.append(float(values[0][0]))


class CountingPersist(NodeGraphPersist):
    """Counts what a graph writes to its definition."""

    def __init__(self):
        self.writes = 0

    @property
    def data_dir_path(self) -> Path:
        return Path(".")

    def _count(self, *args):
        self.writes += 1

    add_input_port = remove_input_port = add_output_port = remove_output_port = _count
    add_node = remove_node = update_edges = update_node = _count
    update_properties = update_graph_properties = _count


def make_keeping_target(name: str = "target") -> tuple[BaseNodeGraph, KeepNode]:
    """Graph whose input "in" is kept by a node; its output "out" is sent on by the tests."""
    graph = _ported_graph(name, ["in"], ["out"])
    keep = KeepNode("Keep_1")
    graph.add_node(keep)
    graph.connect_input_to_node("in", "Keep_1", "in")
    return graph, keep


def build_main(
    flow: BaseNodeFlow,
    edges: tuple[str, ...] = ("Send_1.out > proxy_1.in", "proxy_1.out > Keep_1.in"),
    sends: float | None = None,
    persist: NodeGraphPersist | None = None,
    graph_cls=BaseNodeGraph,
) -> tuple[BaseNodeGraph, SendNode, GraphProxyNode, KeepNode]:
    """Graph "main" as a loader builds it, not added to the flow: Send_1 > proxy_1
    (of "target") > Keep_1. The nodes first (``sends``: what Send_1 holds by then),
    then the edges in the given order."""
    main = graph_cls("main", {})
    main.set_parent_flow(flow)
    if persist is not None:
        main.set_persist(persist)
    send, proxy, keep = SendNode("Send_1"), GraphProxyNode("proxy_1"), KeepNode("Keep_1")
    for node in (send, proxy, keep):
        main.add_node(node)
    proxy.set_properties({"graph_name": "target"})
    if sends is not None:
        send.send(sends)
    for edge in edges:
        (source_node, source_port), (target_node, target_port) = (
            key.split(".") for key in edge.split(" > ")
        )
        main.connect_nodes(source_node, source_port, target_node, target_port)
    return main, send, proxy, keep


def test_building_a_graph_with_a_proxy_reaches_no_other_graph():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    target.outputs["out"].dispatch([np.array([6.0])])

    main, send, proxy, keep = build_main(flow, sends=1.0)
    target.outputs["out"].dispatch([np.array([7.0])])
    send.send(2.0)

    # Built (as for a definition that is only looked at): nothing went either way
    assert target_keep.kept == [] and keep.kept == []
    assert proxy.outputs["out"].current_values is None
    main.finalize()
    assert target_keep.kept == [] and keep.kept == []


@pytest.mark.parametrize(
    "edges, kept_in_main",
    [
        # The edge into the proxy first: when the output opens, the target holds no newer output
        (("Send_1.out > proxy_1.in", "proxy_1.out > Keep_1.in"), [6.0]),
        (("proxy_1.out > Keep_1.in", "Send_1.out > proxy_1.in"), [6.0]),
    ],
)
def test_entering_the_flow_passes_the_latest_values_once(edges, kept_in_main):
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    target.outputs["out"].dispatch([np.array([6.0])])
    main, _, _, keep = build_main(flow, edges=edges, sends=1.0)

    flow.add_graph(main)

    assert target_keep.kept == [1.0]
    assert keep.kept == kept_in_main


def test_the_proxys_ports_open_in_the_order_of_the_graphs_edges():
    """As if the proxy's edges were made when the graph enters the flow: what an
    opened port sets off passes only the ports opened before it."""
    for edges, kept_in_main in (
        # The input first: the target answers (doubles) while the output is still closed,
        # and the output then passes that answer on, once
        (("Send_1.out > proxy_1.in", "proxy_1.out > Keep_1.in"), [2.0]),
        # The output first: it passes what the target held, then the answer as it comes
        (("proxy_1.out > Keep_1.in", "Send_1.out > proxy_1.in"), [6.0, 2.0]),
    ):
        flow = BaseNodeFlow()
        target = make_target_graph("target")  # in > doubled > out
        flow.add_graph(target)
        target.inputs["in"].dispatch([np.array([3.0])])  # the target holds 6.0 on "out"
        main, _, _, keep = build_main(flow, edges=edges, sends=1.0)

        flow.add_graph(main)

        assert keep.kept == kept_in_main


def test_values_pass_at_once_while_the_graph_is_in_the_flow():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    main, send, _, keep = build_main(flow)
    flow.add_graph(main)

    # Before any node of main is activated: every value, not only the latest
    send.send(1.0)
    send.send(2.0)
    target.outputs["out"].dispatch([np.array([7.0])])

    assert target_keep.kept == [1.0, 2.0]
    assert keep.kept == [7.0]


def test_a_proxy_given_its_target_in_a_running_graph_opens_at_once():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    target.outputs["out"].dispatch([np.array([6.0])])
    main = BaseNodeGraph("main", {})
    flow.add_graph(main)
    proxy = GraphProxyNode("proxy_1")
    main.add_node(proxy)

    proxy.set_properties({"graph_name": "target"})

    np.testing.assert_array_equal(proxy.outputs["out"].current_values[0], np.array([6.0]))
    proxy.inputs["in"].dispatch([np.array([1.0])])
    assert target_keep.kept == [1.0]


def test_the_same_target_applied_again_passes_nothing_again():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    target.outputs["out"].dispatch([np.array([6.0])])
    main, _, proxy, keep = build_main(flow, sends=1.0)
    flow.add_graph(main)

    proxy.set_properties({"graph_name": "target"})

    assert target_keep.kept == [1.0]
    assert keep.kept == [6.0]


def test_a_graph_that_is_not_in_the_flow_is_refused_and_nothing_changes():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    main, send, proxy, _ = build_main(flow)
    flow.add_graph(main)

    with pytest.raises(ValueError, match="'no_such_graph' is not in the flow"):
        proxy.set_properties({"graph_name": "no_such_graph"})

    assert proxy.properties["graph_name"] == "target"
    assert _proxied_inputs(proxy) == {"in"} and set(proxy.outputs) == {"out"}
    send.send(1.0)
    assert target_keep.kept == [1.0]
    flow.finalize()  # and the node is whole: it ends as any other


def test_a_proxy_without_a_flow_takes_no_target():
    graph = BaseNodeGraph("main", {})
    proxy = GraphProxyNode("proxy_1")
    graph.add_node(proxy)

    with pytest.raises(ValueError, match="no flow"):
        proxy.set_properties({"graph_name": "target"})
    proxy.set_properties({"graph_name": ""})  # no target is no reference

    assert _proxied_inputs(proxy) == set() and proxy.outputs == {}


def test_a_graph_refers_neither_to_itself_nor_in_a_cycle():
    flow = BaseNodeFlow()
    flow.add_graph(_ported_graph("a", ["in"], ["out"]))
    b = _ported_graph("b", [], [])
    b.set_parent_flow(flow)
    to_a = GraphProxyNode("proxy_1")
    b.add_node(to_a)
    to_a.set_properties({"graph_name": "a"})
    flow.add_graph(b)

    # A new definition of "a", built beside the one that runs
    new_a = BaseNodeGraph("a", {})
    new_a.set_parent_flow(flow)
    proxy = GraphProxyNode("proxy_1")
    new_a.add_node(proxy)

    with pytest.raises(ValueError, match="cannot refer to itself"):
        proxy.set_properties({"graph_name": "a"})
    with pytest.raises(ValueError, match="'b' refers to 'a'"):
        proxy.set_properties({"graph_name": "b"})
    assert proxy.properties["graph_name"] == ""


def test_without_a_target_the_proxy_has_no_ports_and_no_edges():
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, _, proxy, _ = build_main(flow)
    flow.add_graph(main)

    proxy.set_properties({"graph_name": ""})

    assert _proxied_inputs(proxy) == set() and proxy.outputs == {}
    assert list(main.get_edges()) == []


def test_a_new_target_keeps_only_the_edges_at_ports_it_has_too():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    other = _ported_graph("other", ["in"], ["result"])
    other_received: list[float] = []
    other.inputs["in"].subscribe(1, lambda values: other_received.append(float(values[0][0])))
    flow.add_graph(other)
    main, send, proxy, _ = build_main(flow)
    flow.add_graph(main)
    send.send(1.0)

    proxy.set_properties({"graph_name": "other"})

    # The edge into "in" is kept and gives the new target its source's latest value;
    # the edge from "out" has no port to be at any more
    assert list(main.get_edges()) == [("Send_1.out", "proxy_1.in")]
    assert other_received == [1.0]
    send.send(2.0)
    assert other_received == [1.0, 2.0] and target_keep.kept == [1.0]


def test_the_proxy_follows_the_ports_the_target_gets_and_loses_while_it_runs():
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, _, proxy, _ = build_main(flow)
    flow.add_graph(main)
    value_types = [PortValueType(DataType.Float64)]

    target.add_input_port(StaticTypeInputPort("more", value_types))
    target.add_output_port(StaticTypeOutputPort("extra", value_types))
    assert list(proxy.inputs) == ["@graph_name", "in", "more"]
    assert list(proxy.outputs) == ["out", "extra"]

    extra = target.outputs["extra"]
    extra.dispatch([np.array([5.0])])
    np.testing.assert_array_equal(proxy.outputs["extra"].current_values[0], np.array([5.0]))

    target.remove_input_port("more")
    target.remove_output_port("extra")
    assert list(proxy.inputs) == ["@graph_name", "in"]
    assert list(proxy.outputs) == ["out"]
    assert not extra.has_callback(id(proxy))  # the port that left passes nothing on


def test_an_edge_at_a_port_the_target_lost_waits_and_delivers_again_when_it_is_back():
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, send, proxy, keep = build_main(flow)
    flow.add_graph(main)
    send.send(1.0)
    persist = CountingPersist()
    main.set_persist(persist)
    edges = list(main.get_edges())

    target.remove_input_port("in")
    target.remove_output_port("out")

    # The wiring is main's own: it waits, and nothing of main's definition is written
    assert _proxied_inputs(proxy) == set() and proxy.outputs == {}
    assert list(main.get_edges()) == edges
    assert [edge.valid for edge in main._edges.values()] == [False, False]
    send.send(2.0)

    value_types = [PortValueType(DataType.Float64)]
    received: list[float] = []
    port = StaticTypeInputPort("in", value_types)
    port.subscribe(1, lambda values: received.append(float(values[0][0])))
    target.add_input_port(port)
    target.add_output_port(StaticTypeOutputPort("out", value_types))

    # Back in place, and each passes its source's latest value on once
    assert list(main.get_edges()) == edges
    assert [edge.valid for edge in main._edges.values()] == [True, True]
    assert received == [2.0]
    target.outputs["out"].dispatch([np.array([9.0])])
    assert keep.kept == [9.0]
    assert persist.writes == 0


def test_nothing_passes_after_the_proxys_graph_left_the_flow():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    main, send, proxy, keep = build_main(flow)
    flow.add_graph(main)

    flow.remove_graph("main")

    send.send(1.0)
    proxy.inputs["in"].dispatch([np.array([2.0])])
    target.outputs["out"].dispatch([np.array([3.0])])
    target.add_input_port(StaticTypeInputPort("more", [PortValueType(DataType.Float64)]))
    assert target_keep.kept == [] and keep.kept == []
    assert _proxied_inputs(proxy) == {"in"}  # the target's ports are not followed any more


# -- the connection opens as a whole, and only while the reference holds -------------------


def test_a_graph_whose_proxy_cannot_open_is_not_added_and_can_be_added_again():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    main, send, _, keep = build_main(flow, sends=1.0)
    target_keep.fails = True  # a node of the target raises on the value passed to it

    with pytest.raises(RuntimeError, match="Keep_1 fails"):
        flow.add_graph(main)

    # Not added, and the connection is closed again: nothing passes either way
    assert flow.get_graph("main") is None and not main.is_in_flow
    target_keep.fails = False
    send.send(2.0)
    target.outputs["out"].dispatch([np.array([7.0])])
    assert target_keep.kept == [] and keep.kept == []

    flow.add_graph(main)

    assert target_keep.kept == [2.0] and keep.kept == [7.0]


def test_a_graph_is_not_added_while_the_target_of_a_proxy_is_not_in_the_flow():
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, _, _, keep = build_main(flow, sends=1.0)
    flow.remove_graph("target")  # it left after the name was applied

    with pytest.raises(ValueError, match="proxy_1: Graph 'target' is not in the flow"):
        flow.add_graph(main)
    assert flow.get_graph("main") is None

    # The target is the graph of that name that is there when main is added
    again, again_keep = make_keeping_target()
    flow.add_graph(again)
    again.outputs["out"].dispatch([np.array([8.0])])
    flow.add_graph(main)

    assert again_keep.kept == [1.0] and keep.kept == [8.0]
    assert flow.find_referrers("target") == ["main"]


def test_the_proxy_has_the_ports_the_target_has_when_its_graph_is_added():
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, _, proxy, _ = build_main(flow)
    # After main was built: the target's ports change
    target.add_output_port(StaticTypeOutputPort("extra", [PortValueType(DataType.Float64)]))
    target.remove_output_port("out")

    flow.add_graph(main)

    assert list(proxy.outputs) == ["extra"]
    assert [(key, edge.valid) for key, edge in main._edges.items()] == [
        (("Send_1.out", "proxy_1.in"), True),
        (("proxy_1.out", "Keep_1.in"), False),
    ]
    target.outputs["extra"].dispatch([np.array([5.0])])
    np.testing.assert_array_equal(proxy.outputs["extra"].current_values[0], np.array([5.0]))


def test_the_proxies_of_a_graph_open_in_the_order_of_its_nodes():
    flow = BaseNodeFlow()
    opened: list[str] = []
    for name, held in (("first", 5.0), ("second", 6.0)):
        target = _ported_graph(name, ["in"], ["out"])
        target.inputs["in"].subscribe(1, lambda values, name=name: opened.append(name))
        flow.add_graph(target)
        target.outputs["out"].dispatch([np.array([held])])
    main = BaseNodeGraph("main", {})
    main.set_parent_flow(flow)
    send = SendNode("Send_1")
    main.add_node(send)
    keeps: dict[str, KeepNode] = {}
    for name in ("second", "first"):  # the nodes' order: the proxy of "second" first
        proxy = GraphProxyNode(f"to_{name}")
        main.add_node(proxy)
        proxy.set_properties({"graph_name": name})
        keeps[name] = KeepNode(f"Keep_{name}")
        main.add_node(keeps[name])
    send.send(1.0)
    for name in ("first", "second"):  # the edges' order is the other one
        main.connect_nodes("Send_1", "out", f"to_{name}", "in")
        main.connect_nodes(f"to_{name}", "out", f"Keep_{name}", "in")

    flow.add_graph(main)

    assert opened == ["second", "first"]
    # What each target held when main came arrives, once each
    assert keeps["first"].kept == [5.0] and keeps["second"].kept == [6.0]


def test_a_proxy_removed_while_its_graph_is_built_does_not_open():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    main, _, proxy, _ = build_main(flow)
    proxy.inputs["in"].dispatch([np.array([1.0])])

    main.remove_node("proxy_1")
    flow.add_graph(main)

    target.outputs["out"].dispatch([np.array([3.0])])
    assert target_keep.kept == [] and proxy.outputs["out"].current_values is None


def test_a_proxy_removed_from_a_running_graph_passes_nothing_any_more():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    main, send, proxy, keep = build_main(flow)
    flow.add_graph(main)

    main.remove_node("proxy_1")

    assert list(main.get_edges()) == []
    send.send(1.0)
    proxy.inputs["in"].dispatch([np.array([2.0])])
    target.outputs["out"].dispatch([np.array([3.0])])
    assert target_keep.kept == [] and keep.kept == []
    assert flow.find_referrers("target") == []


# -- another target ---------------------------------------------------------------------------


def test_another_target_keeps_the_ports_it_has_too_and_the_old_one_is_left():
    flow = BaseNodeFlow()
    target, target_keep = make_keeping_target()
    flow.add_graph(target)
    other, other_keep = make_keeping_target("other")
    flow.add_graph(other)
    main, send, proxy, keep = build_main(flow)
    order: list[str] = []
    other.inputs["in"].subscribe(1, lambda values: order.append("other"))
    for name in ("A", "B"):  # two more edges from the proxy's source, after the proxy's
        node = KeepNode(name)
        main.add_node(node)
        main.connect_nodes("Send_1", "out", name, "in")
        node.inputs["in"].subscribe(1, lambda values, name=name: order.append(name))
    flow.add_graph(main)
    port = proxy.inputs["in"]
    port.dispatch_flags = [True]

    proxy.set_properties({"graph_name": "other"})

    # The port both targets have is the port it was: its flags, and its edge
    # in its place among the edges of its source
    assert proxy.inputs["in"] is port and port.dispatch_flags == [True]
    send.send(1.0)
    assert order == ["other", "A", "B"]
    # The old target is left: nothing passes to or from it, and its ports are not followed
    assert target_keep.kept == [] and other_keep.kept == [1.0]
    target.outputs["out"].dispatch([np.array([5.0])])
    other.outputs["out"].dispatch([np.array([6.0])])
    assert keep.kept == [6.0]
    target.add_input_port(StaticTypeInputPort("more", [PortValueType(DataType.Float64)]))
    assert _proxied_inputs(proxy) == {"in"}


def test_another_target_drops_the_edges_that_waited_for_a_port_of_the_old_one():
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    flow.add_graph(_ported_graph("other", ["x"], ["y"]))
    main, _, proxy, _ = build_main(flow)
    flow.add_graph(main)
    target.remove_input_port("in")
    target.remove_output_port("out")
    assert len(main.get_edges()) == 2  # they wait for the ports to come back

    proxy.set_properties({"graph_name": "other"})

    assert list(main.get_edges()) == []


def test_a_port_with_other_types_is_made_anew_and_keeps_its_flags():
    text = PortValueType(DataType.String)
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    other = BaseNodeGraph("other", {})
    other.add_input_port(StaticTypeInputPort("in", [text]))
    flow.add_graph(other)
    main, _, proxy, _ = build_main(flow)
    flow.add_graph(main)
    proxy.inputs["in"].dispatch_flags = [True]

    proxy.set_properties({"graph_name": "other"})

    assert proxy.inputs["in"].value_type_list == [text]
    assert proxy.inputs["in"].dispatch_flags == [True]
    # The edge from a number does not fit the port: it is kept, and invalid
    assert [(key, edge.valid) for key, edge in main._edges.items()] == [
        (("Send_1.out", "proxy_1.in"), False)
    ]


# -- the target's ports while the proxy's graph runs ----------------------------------------


def test_the_proxys_ports_keep_their_dispatch_flags_while_the_target_lacks_them():
    f64 = PortValueType(DataType.Float64)
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, _, proxy, _ = build_main(flow)
    # As a loader keeps what a definition stores for a port the target does not have (yet)
    main.keep_missing_input_flags("proxy_1", "more", [True])
    flow.add_graph(main)
    proxy.inputs["in"].dispatch_flags = [True]

    target.remove_input_port("in")
    target.add_input_port(StaticTypeInputPort("in", [f64]))
    target.add_input_port(StaticTypeInputPort("more", [f64]))

    assert proxy.inputs["in"].dispatch_flags == [True]  # the port that came back
    assert proxy.inputs["more"].dispatch_flags == [True]  # the port that came at last


def test_a_port_of_the_target_that_comes_back_with_other_types_is_followed():
    text = PortValueType(DataType.String)
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, _, proxy, _ = build_main(flow)
    flow.add_graph(main)

    target.remove_input_port("in")
    target.add_input_port(StaticTypeInputPort("in", [text]))

    assert proxy.inputs["in"].value_type_list == [text]
    assert [edge.valid for edge in main._edges.values()] == [False, True]


def test_a_port_that_comes_commits_what_it_passed_into_the_proxys_graph():
    flow = BaseNodeFlow()
    target, _ = make_keeping_target()
    flow.add_graph(target)
    main, _, _, keep = build_main(flow, graph_cls=_FlushCountingGraph)
    flow.add_graph(main)
    target.remove_output_port("out")
    held = StaticTypeOutputPort("out", [PortValueType(DataType.Float64)])
    held.dispatch([np.array([9.0])])
    flushed = main.flush_count

    target.add_output_port(held)

    assert keep.kept == [9.0]
    assert main.flush_count == flushed + 1


# -- another target: what is kept of the ports the proxy lost -------------------------------


def test_another_target_with_a_port_the_proxy_lost_gives_its_edges_and_flags_back():
    f64 = PortValueType(DataType.Float64)
    flow = BaseNodeFlow()
    first = _ported_graph("first", ["a", "b"], [])
    flow.add_graph(first)
    flow.add_graph(_ported_graph("second", ["a"], []))
    main = BaseNodeGraph("main", {})
    main.set_parent_flow(flow)
    send, proxy = SendNode("Send_1"), GraphProxyNode("proxy_1")
    main.add_node(send)
    main.add_node(proxy)
    proxy.set_properties({"graph_name": "first"})
    main.connect_nodes("Send_1", "out", "proxy_1", "a")
    flow.add_graph(main)
    proxy.inputs["a"].dispatch_flags = [True]
    first.remove_input_port("a")  # the target loses the port: the edge and the flags wait

    proxy.set_properties({"graph_name": "second"})

    assert [(key, edge.valid) for key, edge in main._edges.items()] == [(("Send_1.out", "proxy_1.a"), True)]
    assert proxy.inputs["a"].dispatch_flags == [True]
    assert main.read_missing_input_flags("proxy_1") is None


def test_another_target_without_a_port_drops_its_edges_and_flags_for_good():
    f64 = PortValueType(DataType.Float64)
    flow = BaseNodeFlow()
    first = _ported_graph("first", ["a"], [])
    flow.add_graph(first)
    second = _ported_graph("second", [], [])
    flow.add_graph(second)
    main = BaseNodeGraph("main", {})
    main.set_parent_flow(flow)
    main.add_node(SendNode("Send_1"))
    proxy = GraphProxyNode("proxy_1")
    main.add_node(proxy)
    proxy.set_properties({"graph_name": "first"})
    main.connect_nodes("Send_1", "out", "proxy_1", "a")
    flow.add_graph(main)
    proxy.inputs["a"].dispatch_flags = [True]

    proxy.set_properties({"graph_name": "second"})
    second.add_input_port(StaticTypeInputPort("a", [f64]))

    assert list(main.get_edges()) == []
    assert proxy.inputs["a"].dispatch_flags == [False]  # nothing was kept for it
    assert main.read_missing_input_flags("proxy_1") is None


def test_another_target_keeps_an_edge_into_a_value_beyond_a_port_both_have():
    f64 = PortValueType(DataType.Float64)
    flow = BaseNodeFlow()
    flow.add_graph(_ported_graph("first", ["x", "w"], []))
    flow.add_graph(_ported_graph("second", ["x"], []))
    main = BaseNodeGraph("main", {})
    main.set_parent_flow(flow)
    main.add_node(SendNode("Send_1"))
    proxy = GraphProxyNode("proxy_1")
    main.add_node(proxy)
    proxy.set_properties({"graph_name": "first"})
    # As a loader keeps them: a value the port does not have, and values
    # written as no value is, at a port both targets have and at one the
    # other target does not have
    for value_name in ("x.5", "x.01", "x.y", "w.3"):
        main.add_invalid_edge("Send_1.out", f"proxy_1.{value_name}")
    flow.add_graph(main)

    proxy.set_properties({"graph_name": "second"})

    assert list(main.get_edges()) == [
        ("Send_1.out", "proxy_1.x.5"),
        ("Send_1.out", "proxy_1.x.01"),
        ("Send_1.out", "proxy_1.x.y"),
    ]
    main.remove_node("proxy_1")
    assert list(main.get_edges()) == []


def test_another_target_drops_an_edge_from_the_proxy_to_itself_at_ports_it_lost():
    flow = BaseNodeFlow()
    first = _ported_graph("first", ["i"], ["o"])
    flow.add_graph(first)
    flow.add_graph(_ported_graph("second", [], []))
    main = BaseNodeGraph("main", {})
    main.set_parent_flow(flow)
    proxy = GraphProxyNode("proxy_1")
    main.add_node(proxy)
    proxy.set_properties({"graph_name": "first"})
    main.connect_nodes("proxy_1", "o", "proxy_1", "i")
    flow.add_graph(main)
    first.remove_input_port("i")
    first.remove_output_port("o")  # both ends wait

    proxy.set_properties({"graph_name": "second"})

    assert list(main.get_edges()) == []

