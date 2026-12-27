import pytest

from nonoha_core.node import BaseNode, BaseNodeFlow, BaseNodeGraph, GraphReferrer


class TrackingNode(BaseNode):
    """Node that records finalize calls."""

    def __init__(self, name: str):
        super().__init__(name, "Tracking")
        self.finalized = False

    def finalize(self):
        self.finalized = True


def make_graph(name: str) -> tuple[BaseNodeGraph, TrackingNode]:
    graph = BaseNodeGraph(name, {})
    node = TrackingNode(f"{name}_node")
    graph.add_node(node)
    return graph, node


def test_add_and_get_graph():
    flow = BaseNodeFlow()
    graph, _ = make_graph("g1")

    flow.add_graph(graph)

    assert flow.get_graph("g1") is graph
    assert flow.get_graph("unknown") is None
    assert list(flow.graph_names) == ["g1"]
    assert flow.graphs == {"g1": graph}


def test_add_graph_sets_parent_flow():
    flow = BaseNodeFlow()
    graph, _ = make_graph("g1")

    flow.add_graph(graph)

    assert graph.parent_flow is flow


def test_add_graph_duplicate_name_raises():
    flow = BaseNodeFlow()
    graph1, _ = make_graph("g1")
    graph2, _ = make_graph("g1")

    flow.add_graph(graph1)
    with pytest.raises(ValueError):
        flow.add_graph(graph2)


def test_graph_names_preserve_insertion_order():
    flow = BaseNodeFlow()
    for name in ["b", "a", "c"]:
        graph, _ = make_graph(name)
        flow.add_graph(graph)

    assert list(flow.graph_names) == ["b", "a", "c"]


def test_remove_graph_finalizes_and_clears_parent_flow():
    flow = BaseNodeFlow()
    graph, node = make_graph("g1")
    flow.add_graph(graph)

    removed = flow.remove_graph("g1")

    assert removed is graph
    assert node.finalized
    assert graph.parent_flow is None
    assert flow.get_graph("g1") is None


def test_remove_graph_unknown_returns_none():
    flow = BaseNodeFlow()
    assert flow.remove_graph("unknown") is None


def test_finalize_finalizes_all_graphs():
    flow = BaseNodeFlow()
    graph1, node1 = make_graph("g1")
    graph2, node2 = make_graph("g2")
    flow.add_graph(graph1)
    flow.add_graph(graph2)

    flow.finalize()

    assert node1.finalized
    assert node2.finalized


def test_add_graph_tells_the_graph_it_was_added():
    flow = BaseNodeFlow()
    graph, _ = make_graph("g1")
    graph.set_parent_flow(flow)  # as while it is built
    told: list[bool] = []
    graph.subscribe_graph_added(1, lambda added: told.append(added.is_in_flow))
    assert not graph.is_in_flow

    flow.add_graph(graph)

    assert told == [True]
    # A new definition built beside the graph the flow holds under the name
    beside, _ = make_graph("g1")
    beside.set_parent_flow(flow)
    assert not beside.is_in_flow
    flow.remove_graph("g1")
    assert not graph.is_in_flow


def test_a_graph_that_cannot_be_told_is_not_added():
    flow = BaseNodeFlow()
    graph, node = make_graph("g1")

    def refuse(added: BaseNodeGraph):
        raise ValueError("a reference does not hold")

    graph.subscribe_graph_added(1, refuse)

    with pytest.raises(ValueError, match="a reference does not hold"):
        flow.add_graph(graph)

    # The caller's again, as a graph that was built: neither held nor finalized
    assert flow.get_graph("g1") is None and not graph.is_in_flow
    assert not node.finalized
    graph.unsubscribe_graph_added(1)
    flow.add_graph(graph)
    assert graph.is_in_flow


# -- references between the graphs -------------------------------------------------------


class ReferNode(BaseNode, GraphReferrer):
    """Node that refers to the graphs its property names (comma-separated)."""

    PROPERTIES = {"to": {"description": "The graphs referred to", "data_type": "str", "default_value": ""}}

    def __init__(self, name: str, order: list[str]):
        super().__init__(name, "Refer")
        self._order = order

    def referenced_graph_names(self):
        return tuple(name for name in str(self.properties["to"]).split(",") if name)

    def finalize(self):
        self._order.append(self.parent_graph.name)


def make_referring_flow() -> tuple[BaseNodeFlow, list[str]]:
    """base <- middle <- top, base <- side, and "alone": top and side are added
    before what would have to end after them."""
    flow = BaseNodeFlow()
    ended: list[str] = []
    for name, to in (
        ("base", ""),
        ("alone", ""),
        ("middle", "base"),
        ("top", "middle"),
        ("side", "base"),
    ):
        graph = BaseNodeGraph(name, {})
        node = ReferNode("Refer_1", ended)
        graph.add_node(node)
        node.properties["to"] = to
        flow.add_graph(graph)
    return flow, ended


def test_a_graph_referrer_is_one_only_by_inheriting_the_interface():
    """The interface answers isinstance from the inheritance: register() is refused."""

    class Plain(BaseNode):
        pass

    assert isinstance(ReferNode("Refer_1", []), GraphReferrer)
    assert issubclass(ReferNode, GraphReferrer)
    assert not isinstance(Plain("Plain_1", "Plain"), GraphReferrer)
    assert not issubclass(Plain, GraphReferrer)
    with pytest.raises(TypeError, match="inheriting"):
        GraphReferrer.register(Plain)
    assert not issubclass(Plain, GraphReferrer)


def test_a_graph_referrer_that_leaves_the_method_out_is_not_instantiated():
    class Unfinished(BaseNode, GraphReferrer):
        pass

    with pytest.raises(TypeError, match="referenced_graph_names"):
        Unfinished("Unfinished_1", "Unfinished")  # pyright: ignore[reportAbstractUsage]  the refusal is what is tested


def test_find_referrers_names_the_graphs_that_refer_to_a_graph():
    flow, _ = make_referring_flow()

    assert flow.find_referrers("base") == ["middle", "side"]
    assert flow.find_referrers("middle") == ["top"]
    assert flow.find_referrers("top") == []
    assert flow.find_referrers("unknown") == []


def test_a_graph_refers_through_the_nodes_it_has_now():
    """A node that refers is asked from when it is added until it is removed,
    and answers what it refers to now."""
    flow, ended = make_referring_flow()
    alone = flow.get_graph("alone")
    pointer = ReferNode("Refer_2", ended)
    alone.add_node(pointer)
    pointer.properties["to"] = "base"
    assert flow.find_referrers("base") == ["alone", "middle", "side"]

    pointer.properties["to"] = "top"
    assert flow.find_referrers("base") == ["middle", "side"] and flow.find_referrers("top") == ["alone"]

    alone.remove_node("Refer_2")
    assert flow.find_referrers("top") == []


def test_a_graph_is_added_only_after_the_graphs_its_nodes_refer_to():
    """Whatever kind of node refers: the flow looks every reference up as it adds a graph."""
    flow = BaseNodeFlow()
    user = BaseNodeGraph("user", {})
    node = ReferNode("Refer_1", [])
    user.add_node(node)
    node.properties["to"] = "base"

    with pytest.raises(ValueError, match="'base' is not in the flow"):
        flow.add_graph(user)
    assert flow.get_graph("user") is None and user.parent_flow is None

    flow.add_graph(BaseNodeGraph("base", {}))
    flow.add_graph(user)
    assert flow.find_referrers("base") == ["user"]


def test_require_referenced_graph_gives_the_graph_or_says_why_not():
    flow, _ = make_referring_flow()

    assert flow.require_referenced_graph("alone", "top") is flow.get_graph("top")
    with pytest.raises(ValueError, match="'unknown' is not in the flow"):
        flow.require_referenced_graph("alone", "unknown")
    with pytest.raises(ValueError, match="'base' cannot refer to itself"):
        flow.require_referenced_graph("base", "base")
    with pytest.raises(ValueError, match="'base' cannot refer to 'side': 'side' refers to 'base'"):
        flow.require_referenced_graph("base", "side")
    # Through another graph: top refers to middle, which refers to base
    with pytest.raises(ValueError, match="'base' cannot refer to 'top': 'middle' refers to 'base'"):
        flow.require_referenced_graph("base", "top")


def test_finalize_ends_a_graph_before_the_graphs_it_refers_to():
    flow, ended = make_referring_flow()

    flow.finalize()

    assert ended.index("top") < ended.index("middle") < ended.index("base")
    assert ended.index("side") < ended.index("base")
    assert sorted(ended) == ["alone", "base", "middle", "side", "top"]
