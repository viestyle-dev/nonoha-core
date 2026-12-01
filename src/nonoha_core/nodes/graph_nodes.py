from typing import Any, Callable
import numpy as np
import logging

from ..node import (
    BaseNodeGraph,
    BaseNode,
    GraphReferrer,
    NodeDoc,
    add_node_input_port,
    add_node_output_port,
    remove_node_input_port,
    remove_node_output_port,
    replace_node_output_port,
)
from ..port import (
    StaticTypeOutputPort,
    StaticTypeInputPort,
    StaticTypePort,
    PortValue,
)
from ..data_type import (
    DataType,
    PortValueType,
    PropertyDataType,
    name_to_port_value_type,
)

logger = logging.getLogger(__name__)


class GraphProxyNode(BaseNode, GraphReferrer):
    """Stands for another graph of the same flow (the target) inside this one.

    The node has the target's own ports as its ports and is the connection
    between the two graphs: a value that reaches one of the node's inputs
    goes into the target's input of that name, and what the target puts on
    one of its outputs comes out of the node's output of that name.

    The connection is open while the node's graph is one of the flow's
    graphs, and closed while that graph is built (a definition is also built
    only to see whether it builds, beside the graph that runs: building
    reaches no other graph). Opening it is like making the node's edges at
    that moment, in the order of the graph's edges: each port passes the
    latest value of its source once (an output: what the target's output
    holds; an input: the latest value it received), and from then on values
    pass at once, as along an edge inside a graph. While it is closed an
    input only keeps the latest value it receives.

    The target is named by ``graph_name`` and looked up in the flow
    (``BaseNodeFlow.require_referenced_graph``): when the name is applied,
    and again when the node's graph is added to the flow. It must be in the
    flow both times, and it stays there while this node's graph runs (a
    graph is started after the graphs it refers to and stopped before them:
    the flow's host keeps that order). A name whose graph is not there is an
    error and changes nothing. A name that arrives as a value on the
    ``@graph_name`` port is applied the same way while the graph runs; the
    host knows of that reference only from then on.

    The node's ports follow the target's (the ports of a running graph can
    be added and removed). An edge at a port the target no longer has stays
    in this graph as an invalid edge, and delivers again when a port of that
    name is back: what is done to the target never rewrites this graph.
    Changing ``graph_name`` is a change of this graph: the ports the new
    target has too stay as they are, and the edges at ports it does not have
    go.

    Note on flush propagation: this node subscribes to the target graph's
    ``flush_outputs`` and re-flushes its parent graph, but firing those
    callbacks is left to ``BaseNodeGraph`` subclasses
    (``flush_outputs`` is a no-op hook). Data transfer itself rides direct
    port subscriptions, so the proxy works even when flush callbacks never
    fire.
    """

    @classmethod
    def describe(cls, properties=None):
        return NodeDoc(
            description="Proxy node that references and executes another graph",
            category="Graph",
            inputs={},
            outputs={},
        )

    PROPERTIES = {
        "graph_name": {
            "description": "Name of the graph to run",
            "data_type": "str",
            "default_value": "",
        },
    }

    @classmethod
    def find_referenced_graph_names(cls, properties):
        graph_name = properties.get("graph_name")
        return (graph_name,) if isinstance(graph_name, str) and graph_name else ()

    def __init__(self, name: str):
        super().__init__(name, "GraphProxy")

        self._graph_name: str = str(self.properties["graph_name"])
        self._graph: BaseNodeGraph | None = None  # the target: the ports are its ports
        self._is_open = False  # values pass between the two graphs

    def set_parent_graph(self, parent_graph: BaseNodeGraph):
        self.parent_graph = parent_graph

        parent_graph.subscribe_graph_added(id(self), self._on_parent_graph_added)

    def set_properties(self, properties: dict[str, PropertyDataType]):
        if "graph_name" in properties:
            graph_name = properties["graph_name"]
            if not isinstance(graph_name, str):
                raise ValueError("graph_name must be a string")

            # Look up first: a name that cannot be referred to changes nothing
            graph = self._require_target(graph_name)

            # The same target applied again changes nothing: the ports follow
            # it already. Another one: the name and the target change together,
            # before the ports are made (which may pass values on)
            if graph is not self._graph:
                self._close()
                self._graph = graph
                self._graph_name = graph_name
                self.properties["graph_name"] = graph_name
                self._follow_ports()
                parent_graph = self.parent_graph
                if parent_graph is not None:
                    # A change of this graph: the wiring of the ports the new
                    # target does not have is not kept
                    parent_graph.disconnect_all_from_missing_node_ports(self.name)
                    if parent_graph.is_in_flow:
                        self._open()

        if self.parent_graph is not None:
            self.parent_graph.notify_node_updated(self)

    def finalize(self):
        """Close the connection. (Also runs for a node that was never activated.)"""
        self._close()
        if self.parent_graph is not None:
            self.parent_graph.unsubscribe_graph_added(id(self))

    # -- the target ---------------------------------------------------------------------

    def _require_target(self, graph_name: str) -> BaseNodeGraph | None:
        """The graph ``graph_name`` stands for (None: no name). ValueError,
        saying why, when this node's graph cannot refer to it."""
        if not graph_name:
            return None
        parent_graph = self.parent_graph
        flow = parent_graph.parent_flow if parent_graph is not None else None
        if parent_graph is None or flow is None:
            raise ValueError(f"{self.name}: no flow to look graph {graph_name!r} up in")
        try:
            return flow.require_referenced_graph(parent_graph.name, graph_name)
        except ValueError as e:
            raise ValueError(f"{self.name}: {e}") from None

    def _proxied_input_names(self) -> list[str]:
        """The inputs that mirror the target graph's (the node's own property ports are not)."""
        return [name for name in self.inputs if not name.startswith(self.PROPERTY_PORT_PREFIX)]

    def _follow_ports(self):
        """Make the node's ports the target's ports: names, types and order
        (without a target: no ports).

        A port that is as the target's stays as it is, with its edges, its
        dispatch flags and its latest value. A port that goes leaves its edges
        as invalid edges and its dispatch flags with the graph; a port that
        comes takes them back (``remove_node_*_port``, ``add_node_*_port``).
        A port whose types changed goes and comes: its flags stay when the
        number of values is the same. While the connection is open, a port
        that comes is opened.

        Every step goes through the ports in a list's order, never a set's
        (that order changes with every run), so what a client is shown and
        the order values are passed on in are the same on every run.
        """
        graph = self._graph
        graph_inputs = graph.inputs if graph is not None else {}
        graph_outputs = graph.outputs if graph is not None else {}

        # Inputs: the mirrored ports end up in the target's order, after the
        # node's own property ports
        for name in self._proxied_input_names():
            port = self.inputs[name]
            graph_port = graph_inputs.get(name)
            if graph_port is not None and graph_port.value_type_list == port.value_type_list:
                continue
            port.unsubscribe(id(self))
            remove_node_input_port(self, name)
        for name, graph_port in graph_inputs.items():
            if name in self.inputs:
                continue
            add_node_input_port(self, StaticTypeInputPort(name, graph_port.value_type_list))
            if self._is_open:
                self._open_input(name)
        for name in graph_inputs:
            self.inputs[name] = self.inputs.pop(name)

        # Outputs: ports of this node (not the target's own), in the target's order
        for name in list(self.outputs):
            graph_port = graph_outputs.get(name)
            if (
                graph_port is not None
                and graph_port.value_type_list == self.outputs[name].value_type_list
            ):
                continue
            remove_node_output_port(self, name)
        for name, graph_port in graph_outputs.items():
            if name in self.outputs:
                continue
            add_node_output_port(self, StaticTypeOutputPort(name, graph_port.value_type_list))
            if self._is_open:
                self._open_output(name)
        for name in graph_outputs:
            self.outputs[name] = self.outputs.pop(name)

    # -- the connection ---------------------------------------------------------------------

    def _on_parent_graph_added(self, parent_graph: BaseNodeGraph):
        # The target as it is now: it was looked up when the name was applied,
        # and its ports may have changed since
        self._graph = self._require_target(self._graph_name)
        self._follow_ports()
        self._open()

    def _open(self):
        """Let values pass between the two graphs, from the latest values on.

        Port by port in the order of the graph's edges, as if the node's
        edges were made now: a port that is opened passes on its source's
        latest value, and what that sets off finds the ports opened so far.
        As a whole or not at all: when a value that is passed on raises, the
        connection is closed again and the error is raised.
        """
        graph = self._graph
        parent_graph = self.parent_graph
        if self._is_open or graph is None or parent_graph is None:
            return

        self._is_open = True
        try:
            graph.subscribe_flush_outputs(id(self), self._on_graph_flush_outputs)
            graph.subscribe_port_added(id(self), self._on_graph_port_added)
            graph.subscribe_port_removed(id(self), self._on_graph_port_removed)

            # This node's ports in the order of the graph's edges, gathered
            # first (what a passed value sets off may change the edges)
            own = f"{self.name}."
            start = len(own)
            outputs_in_order: list[str] = []
            inputs_in_order: list[str] = []
            ends: list[tuple[bool, str]] = []  # (an output, the name)
            for source_key, target_key in parent_graph.get_edges():
                if source_key.startswith(own):
                    name = source_key[start:]
                    if name not in outputs_in_order:
                        outputs_in_order.append(name)
                        ends.append((True, name))
                if target_key.startswith(own):
                    name = target_key[start:].split(".", 1)[0]
                    if name not in inputs_in_order:
                        inputs_in_order.append(name)
                        ends.append((False, name))
            for is_output, name in ends:
                if is_output:
                    if name in graph.outputs:
                        self._open_output(name)
                elif name in graph.inputs:
                    self._open_input(name)
            # The ports without an edge (an edge made later finds them open)
            for name in graph.outputs:
                if name not in outputs_in_order:
                    self._open_output(name)
            for name in graph.inputs:
                if name not in inputs_in_order:
                    self._open_input(name)
        except Exception:
            self._close()
            raise

    def _open_input(self, name: str):
        graph = self._graph
        assert graph is not None
        port = self.inputs[name]

        # The value path: the target's port and its flush are looked up once, here
        dispatch = graph.inputs[name].dispatch
        flush = graph.flush_outputs

        def pass_on(values: list[PortValue]):
            dispatch(values)
            # Dispatching into another graph: its outputs are committed here
            flush()

        port.subscribe(id(self), pass_on)
        if port.current_values is not None:
            pass_on(port.current_values)

    def _open_output(self, name: str):
        graph = self._graph
        assert graph is not None
        port = self.outputs[name]
        source = graph.outputs[name]

        source.subscribe(id(self), port.dispatch)
        if source.current_values is not None:
            port.dispatch(source.current_values)

    def _close(self):
        """Stop values from passing. The ports and their edges stay; an input
        keeps the latest value it receives."""
        if not self._is_open:
            return
        self._is_open = False
        for name in self._proxied_input_names():
            self.inputs[name].unsubscribe(id(self))
        graph = self._graph
        if graph is not None:
            for name in self.outputs:
                source = graph.outputs.get(name)
                if source is not None:
                    source.unsubscribe(id(self))
            graph.unsubscribe_flush_outputs(id(self))
            graph.unsubscribe_port_added(id(self))
            graph.unsubscribe_port_removed(id(self))

    def _on_graph_port_added(self, port: StaticTypePort):
        self._follow_ports()
        if self.parent_graph is not None:
            # The port that came may have passed a value into this graph, and who
            # changed the target's ports commits the target's outputs only
            self.parent_graph.flush_outputs()

    def _on_graph_port_removed(self, port: StaticTypePort):
        # (An output of the target passed its values on to this node)
        port.unsubscribe(id(self))
        self._follow_ports()

    def _on_graph_flush_outputs(self):
        if self.parent_graph is not None:
            self.parent_graph.flush_outputs()


# Per-slot (python cast, numpy dtype) builders for the scalar types
# GraphPropertiesChangedNode.set_properties allows.
_VALUE_BUILDERS: dict[DataType, tuple[Callable[[Any], Any], Any]] = {
    DataType.Int8: (int, np.int8),
    DataType.Uint8: (int, np.uint8),
    DataType.Int16: (int, np.int16),
    DataType.Uint16: (int, np.uint16),
    DataType.Int32: (int, np.int32),
    DataType.Uint32: (int, np.uint32),
    DataType.Int64: (int, np.int64),
    DataType.Uint64: (int, np.uint64),
    DataType.Float32: (float, np.float32),
    DataType.Float64: (float, np.float64),
    DataType.Bool: (bool, np.bool_),
    DataType.String: (str, np.dtypes.StringDType()),  # type: ignore
}


class GraphPropertiesChangedNode(BaseNode):
    @classmethod
    def describe(cls, properties=None):
        return NodeDoc(
            description="Emit selected property values when graph properties change",
            category="Graph",
            inputs={},
            outputs={"properties": ""},
        )

    PROPERTIES = {
        "selector": {
            "description": "Comma-separated names of the graph properties to emit",
            "data_type": "str",
            "default_value": "property_name",
        },
        "value_type_list": {
            "description": "Comma-separated value types, one per selected property",
            "data_type": "str",
            "default_value": "i32",
        },
    }

    def __init__(self, name: str):
        super().__init__(name, "GraphPropertiesChanged")

        self._selector: list[str] = str(self.properties["selector"]).split(",")
        self._value_type_list: list[PortValueType] = [
            name_to_port_value_type(name)
            for name in str(self.properties["value_type_list"]).split(",")
        ]

        output_properties = StaticTypeOutputPort("properties", self._value_type_list)
        self._output_properties = output_properties

        self.outputs[output_properties.name] = output_properties

        self._warned_missing_keys: set[str] = set()
        self._warned_cast_keys: set[str] = set()
        self._selector_set: frozenset[str] = frozenset()
        self._emit_plan: list[tuple[str, Callable[[Any], Any], Any, PortValue]] = []
        self._rebuild_emit_plan()

    def set_properties(self, properties: dict[str, PropertyDataType]):
        selector = self._selector
        if "selector" in properties:
            selector_str = properties["selector"]
            if not isinstance(selector_str, str):
                raise ValueError("selector must be a string")
            selector = selector_str.split(",")

        value_type_list = self._value_type_list
        if "value_type_list" in properties:
            value_type_list_str = properties["value_type_list"]
            if not isinstance(value_type_list_str, str):
                raise ValueError("value_type_list must be a string")
            value_type_list = [
                name_to_port_value_type(name) for name in value_type_list_str.split(",")
            ]
            # Validate: must be scalar and numeric/bool/string type
            allowed_types = {
                DataType.Int8,
                DataType.Uint8,
                DataType.Int16,
                DataType.Uint16,
                DataType.Int32,
                DataType.Uint32,
                DataType.Int64,
                DataType.Uint64,
                DataType.Float32,
                DataType.Float64,
                DataType.Bool,
                DataType.String,
            }
            for vt in value_type_list:
                if vt.shape != ():
                    raise ValueError(f"value_type must be scalar, got shape {vt.shape}")
                if vt.data_type not in allowed_types:
                    raise ValueError(
                        f"value_type must be numeric/bool/string, got {vt.data_type}"
                    )

        if len(selector) != len(value_type_list):
            raise ValueError("selector and value_type_list must have the same length")

        new_output_properties = self._output_properties
        if value_type_list != self._value_type_list:
            new_output_properties = StaticTypeOutputPort("properties", value_type_list)

        if new_output_properties != self._output_properties:
            replace_node_output_port(
                self, self._output_properties, new_output_properties
            )
            self._output_properties = new_output_properties

        self._value_type_list = value_type_list
        self._selector = selector

        self.properties["selector"] = ",".join(selector)
        self.properties["value_type_list"] = ",".join([t.name for t in value_type_list])

        self._rebuild_emit_plan()
        self._warn_missing_selector_keys()

        if self.parent_graph is not None:
            self.parent_graph.notify_node_updated(self)

    def finalize(self):
        if self.parent_graph is not None:
            self.parent_graph.unsubscribe_properties_changed(id(self))

    def set_parent_graph(self, parent_graph):
        self.parent_graph = parent_graph

        parent_graph.subscribe_properties_changed(id(self), self._on_properties_changed)
        self._warn_missing_selector_keys()

    def activate(self):
        # Emit the current property snapshot once at activation. Skip if
        # something already emitted (the engine loader fires graph
        # set_properties with the full property dict before activation).
        if self.parent_graph is None:
            return
        if self._output_properties.current_values is not None:
            return
        self._on_properties_changed(self.parent_graph.properties)

    def _rebuild_emit_plan(self):
        # Selector and value types only change here (cold path); the
        # emission path reuses the precomputed plan. Empty arrays are
        # element-free, so sharing one instance per slot is safe.
        plan = []
        for name, value_type in zip(self._selector, self._value_type_list):
            cast, dtype = _VALUE_BUILDERS[value_type.data_type]
            plan.append((name, cast, dtype, np.array([], dtype=dtype)))
        self._selector_set = frozenset(self._selector)
        self._emit_plan = plan

    def _warn_missing_selector_keys(self):
        graph = self.parent_graph
        if graph is None:
            return
        for name in self._selector:
            if name not in graph.properties and name not in self._warned_missing_keys:
                self._warned_missing_keys.add(name)
                logger.warning(
                    f"{self.name}: selector key {name!r} not found in graph "
                    f"properties (declared: {sorted(graph.properties)})"
                )

    def _on_properties_changed(self, properties: dict[str, PropertyDataType]):
        if self._selector_set.isdisjoint(properties):
            return
        graph = self.parent_graph
        if graph is None:
            return
        base = graph.properties
        values: list[PortValue] = []
        for name, cast, dtype, empty in self._emit_plan:
            v = properties.get(name, base.get(name))
            if v is None:
                values.append(empty)
                continue
            try:
                values.append(np.array([cast(v)], dtype=dtype))
            except (TypeError, ValueError, OverflowError) as e:
                # Graph properties-changed callbacks must not raise; a value
                # that cannot be represented in the selected type becomes
                # "no value" for its slot.
                values.append(empty)
                if name not in self._warned_cast_keys:
                    self._warned_cast_keys.add(name)
                    logger.warning(
                        f"{self.name}: cannot represent property {name!r} "
                        f"value {v!r} in the selected type: {e}"
                    )
        self._output_properties.dispatch(values)
        # No flush: configuration-path emission — the caller of
        # set_properties()/activate() owns the commit (see
        # BaseNodeGraph.flush_outputs).


class GraphLoadedNode(BaseNode):
    @classmethod
    def describe(cls, properties=None):
        return NodeDoc(
            description="Emit a signal when the parent graph is loaded",
            category="Graph",
            inputs={},
            outputs={"loaded": ""},
        )

    def __init__(self, name: str):
        super().__init__(name, "GraphLoaded")

        output_loaded = StaticTypeOutputPort("loaded", [PortValueType(DataType.Bool)])
        self._output_loaded = output_loaded

        self.outputs[output_loaded.name] = output_loaded

    def finalize(self):
        if self.parent_graph is not None:
            self.parent_graph.unsubscribe_graph_loaded(id(self))

    def set_parent_graph(self, parent_graph: BaseNodeGraph):
        self.parent_graph = parent_graph

        parent_graph.subscribe_graph_loaded(id(self), self._on_graph_loaded)

    def _on_graph_loaded(self, graph: BaseNodeGraph):
        self._output_loaded.dispatch([np.array([True], dtype=np.bool_)])
