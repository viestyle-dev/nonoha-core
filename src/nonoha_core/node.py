from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import (
    Callable,
    ClassVar,
    Generic,
    Iterable,
    KeysView,
    Required,
    TypeAlias,
    TypeVar,
    TypedDict,
    NotRequired,
)
import logging

from .port import (
    PortCallback,
    PortValue,
    StaticTypeInputPort,
    StaticTypeOutputPort,
    StaticTypePort,
    make_edge_dispatch,
    make_index_dispatch,
    port_is_connectable,
    port_is_connectable_with_index,
)

from .data_type import PropertyDataType, name_to_port_value_type

logger = logging.getLogger(__name__)


@dataclass(slots=True, frozen=True)
class EnvDoc:
    """An environment value a node reads (see ``nonoha_core.environment``).

    Declaring it lets tools list what to set and lets hosts accept a value
    for it; the value itself is never part of the catalog.
    """

    name: str
    description: str = ""
    url: str = ""  # where to get it (e.g. the provider's API key page)


@dataclass(slots=True, frozen=True)
class NodeDoc:
    """Catalog documentation for a node. Not used on the data path."""

    description: str = ""
    category: str = ""
    inputs: dict[str, str] = field(default_factory=dict)
    outputs: dict[str, str] = field(default_factory=dict)
    # Environment values the node reads with its current properties
    env: tuple[EnvDoc, ...] = ()


class PropertyDescription(TypedDict, total=False):
    description: Required[str]
    data_type: str  # PortValueType name: "f64", "i32", "str", "bool", etc.
    default_value: PropertyDataType
    min_value: int | float | None
    max_value: int | float | None


class BaseNode:
    PROPERTIES: ClassVar[dict[str, PropertyDescription]] = {}

    @classmethod
    def describe(
        cls, properties: dict[str, PropertyDataType] | None = None
    ) -> NodeDoc | None:
        """Return catalog documentation for this node.

        Args:
            properties: Current property values for dynamic port descriptions.
                        None uses default properties.
        Returns:
            NodeDoc, or None if no documentation is provided.
        """
        return None

    PROPERTY_PORT_PREFIX: ClassVar[str] = "@"

    def __init__(self, name: str, type: str):
        self._name = name
        self._type = type
        self._is_active = False

        self.inputs: dict[str, StaticTypeInputPort] = {}
        self.outputs: dict[str, StaticTypeOutputPort] = {}

        # Auto-initialize properties from PROPERTIES class variable
        self.properties: dict[str, PropertyDataType] = {
            key: desc["default_value"]
            for key, desc in self.PROPERTIES.items()
            if "default_value" in desc
        }
        self.parent_graph: "BaseNodeGraph[NodeGraphPersist] | None" = None

        # Property port grouping (configured at graph level)
        self._property_group_by_key: dict[str, _PropertyGroup] = {}

        # Auto-create property ports from PROPERTIES
        self._auto_create_property_ports()

    @property
    def is_active(self) -> bool:
        """Whether the node is in operational state (after activate, before finalize)."""
        return self._is_active

    def _do_activate(self):
        """Called by the system. Sets is_active and calls activate().
        Do not call directly — the framework calls this at the right time.
        """
        self._is_active = True
        self.activate()

    def activate(self):
        """Called when the node is added to a running graph.
        Override to set up runtime resources (event loop, threads, connections).
        __init__ must remain side-effect-free; move runtime initialization here.
        """
        pass

    def _do_finalize(self):
        """Called by the system. Calls finalize() and clears is_active.
        Do not call directly — the framework calls this at the right time.
        """
        self.finalize()
        self._is_active = False

    def finalize(self):
        """Called when the node is removed from a graph.
        Override to release runtime resources. No need to call super().

        Runs on the event loop and must not wait there for a thread, a child
        process, a device or the network to end: it tells them to stop, and
        ``wait_finalized`` waits. Also called for a node that was never
        activated (a graph that was built and not started).
        """
        pass

    async def wait_finalized(self):
        """Return when what finalize() told to stop has ended.

        Override in a node whose release takes time, and await the end here
        without blocking the event loop (a thread:
        ``await asyncio.to_thread(thread.join)``). Whoever removes the node
        awaits this after finalize() and before it starts anything else, so
        what the node held is free for the next one that takes it. The end
        must come by itself (a child that does not leave is killed by the
        node, not waited for forever).
        """
        pass

    @property
    def name(self):
        return self._name

    @property
    def type(self):
        return self._type

    def set_properties(self, properties: dict[str, PropertyDataType]):
        pass

    def set_parent_graph(self, parent_graph: "BaseNodeGraph"):
        self.parent_graph = parent_graph

    def _auto_create_property_ports(self):
        """Auto-create individual input ports from PROPERTIES entries that have data_type."""
        for key, desc in self.PROPERTIES.items():
            if "data_type" not in desc:
                continue
            port_type = name_to_port_value_type(desc["data_type"])
            port_name = f"{self.PROPERTY_PORT_PREFIX}{key}"
            port = StaticTypeInputPort(port_name, [port_type])
            port.subscribe(
                id(self),
                lambda values, k=key: self._on_single_property(k, values),
            )
            self.inputs[port_name] = port

    def _on_single_property(self, key: str, values: list[PortValue]):
        """Handle a value received on an individual property port."""
        value = values[0][-1]

        if key in self._property_group_by_key:
            pg = self._property_group_by_key[key]
            idx = pg.keys.index(key)
            pg.values_store[idx] = value
            # Same semantics as data port dispatch_flags:
            # fire when flag=True value arrives AND all values are present
            if pg.dispatch_flags[idx] and all(v is not None for v in pg.values_store):
                props: dict[str, PropertyDataType] = {
                    k: v for k, v in zip(pg.keys, pg.values_store)  # type: ignore[misc]
                }
                try:
                    self.set_properties(props)
                except Exception as e:
                    logger.warning(f"Error setting properties: {e}")
        else:
            # Ungrouped: apply immediately
            try:
                self.set_properties({key: value})
            except Exception as e:
                logger.warning(f"Error setting property {key}: {e}")

    def set_property_groups(self, groups: list[dict]):
        """Configure property groups for atomic updates (called from graph layer).

        Each group: {"keys": ["a", "b"], "dispatch_flags": [False, True]}
        Same semantics as data port dispatch_flags.
        """
        self._property_group_by_key = {}
        for group_def in groups:
            keys = group_def["keys"]
            flags = group_def.get("dispatch_flags", [False] * len(keys))
            pg = _PropertyGroup(
                keys=keys, dispatch_flags=flags, values_store=[None] * len(keys)
            )
            for key in keys:
                self._property_group_by_key[key] = pg


@dataclass
class _PropertyGroup:
    """Internal state for a property group with dispatch_flags semantics."""

    keys: list[str]
    dispatch_flags: list[bool]
    values_store: list[PropertyDataType | None] = field(default_factory=list)

    def __post_init__(self):
        if not self.values_store:
            self.values_store = [None] * len(self.keys)


class Edge:
    """An edge's record. While it delivers it holds its two ports and which
    value of ``target`` it feeds (``value``; None: the whole port): its
    callback is on ``source``, keyed by ``id(target)``. An invalid edge holds
    no ports (a port is not there, or the types do not fit)."""

    __slots__ = ("source", "target", "value")

    def __init__(
        self,
        source: StaticTypePort | None = None,
        target: StaticTypePort | None = None,
        value: int | None = None,
    ):
        self.source = source
        self.target = target
        self.value = value

    @property
    def valid(self) -> bool:
        """Whether the edge delivers."""
        return self.source is not None


@dataclass(slots=True)
class _MissingPortKeys:
    """The keys of the edges at a node's ports (or values) it does not have,
    as the graph's edge indexes hold them: the ports it has cannot name them.
    May hold more than are missing (who uses them looks again)."""

    # {node_name}.{port_name}: keys of BaseNodeGraph._source_port_to_edges
    outputs: set[str] = field(default_factory=set)
    # {node_name}.{port_name}(.{index}): keys of BaseNodeGraph._target_port_to_edges
    inputs: set[str] = field(default_factory=set)


class NodeGraphPersist(ABC):

    @property
    @abstractmethod
    def data_dir_path(self) -> Path:
        """Return the directory path where the persist data is stored."""
        pass

    @abstractmethod
    def add_input_port(self, port: StaticTypeInputPort) -> None:
        """Add an input port to the persist storage."""
        pass

    @abstractmethod
    def remove_input_port(self, port_name: str) -> None:
        """Remove an input port from the persist storage."""
        pass

    @abstractmethod
    def add_output_port(self, port: StaticTypeOutputPort) -> None:
        """Add an output port to the persist storage."""
        pass

    @abstractmethod
    def remove_output_port(self, port_name: str) -> None:
        """Remove an output port from the persist storage."""
        pass

    @abstractmethod
    def add_node(self, node: BaseNode) -> None:
        """Add a node to the persist storage."""
        pass

    @abstractmethod
    def remove_node(self, node_name: str) -> None:
        """Remove a node from the persist storage."""
        pass

    @abstractmethod
    def update_edges(self, edges: dict[tuple[str, str], Edge]) -> None:
        """Update the edges in the persist storage."""
        pass

    @abstractmethod
    def update_node(self, node: BaseNode) -> None:
        """Update a node in the persist storage."""
        pass

    @abstractmethod
    def update_properties(self, node: BaseNode) -> None:
        """Update the properties of a node in the persist storage."""
        pass

    @abstractmethod
    def update_graph_properties(self, properties: dict[str, PropertyDataType]) -> None:
        """Update the graph's own properties in the persist storage."""
        pass



# The value numbers of an edge's key, as they are written: looked up, not parsed
_VALUE_INDEXES: dict[str, int] = {str(index): index for index in range(256)}


def extract_last_number(s: str) -> int | None:
    splits = s.split("_")
    if len(splits) == 1:
        return None
    try:
        return int(splits[-1])
    except ValueError:
        return None


PropertiesChangedCallback: TypeAlias = Callable[[dict[str, PropertyDataType]], None]
HiddenChangedCallback: TypeAlias = Callable[[bool], None]
GraphLoadedCallback: TypeAlias = Callable[["BaseNodeGraph"], None]
GraphAddedCallback: TypeAlias = Callable[["BaseNodeGraph"], None]
# (the port of the graph that was added or removed)
GraphPortCallback: TypeAlias = Callable[[StaticTypePort], None]
FlushOutputsCallback: TypeAlias = Callable[[], None]


TPersist = TypeVar("TPersist", bound=NodeGraphPersist)


class BaseNodeGraph(BaseNode, Generic[TPersist]):
    """NodeGraph class includes a collection of nodes and connections between them.

    Included nodes are managed by this class.

    Args:
        BaseNode (_type_): _description_
    """

    def __init__(self, name: str, properties: dict[str, PropertyDataType]):
        super().__init__(name, "NodeGraph")
        self._nodes: dict[str, BaseNode] = {}
        # {node_name} -> node: the nodes that refer to other graphs of the
        # flow, in the nodes' order (who asks for references asks them only)
        self._referrers: dict[str, "GraphReferrer"] = {}

        # ({node_name}).{port_name}(.{index})
        self._edges: dict[tuple[str, str], Edge] = {}

        # ({node_name}).{port_name} -> [edges]
        self._source_port_to_edges: dict[str, list[tuple[str, str]]] = {}
        self._target_port_to_edges: dict[str, list[tuple[str, str]]] = {}

        # {node_name} -> _MissingPortKeys
        # The keys of the edges at ports (or values) the node does not have,
        # kept until the node goes or follows something else (see "what a
        # graph keeps for ports a node does not have"). Read with get and pop:
        # an entry is made by keeping a key
        self._missing_port_keys: defaultdict[str, _MissingPortKeys] = defaultdict(_MissingPortKeys)

        # {node_name} -> {{port_name} -> dispatch_flags}
        # The dispatch flags of input ports the node does not have (only with
        # one on), read by who writes a node's definition. Only the graph
        # writes it: an inner dict that becomes empty goes, a port's list is
        # handed over (not copied)
        self.missing_input_flags: dict[str, dict[str, list[bool]]] = {}

        self._persist: TPersist | None = None
        self.parent_flow: "BaseNodeFlow | None" = None
        self.properties = properties

        self._properties_changed_callbacks: dict[int, PropertiesChangedCallback] = {}
        self._graph_loaded_callbacks: dict[int, GraphLoadedCallback] = {}
        self._graph_added_callbacks: dict[int, GraphAddedCallback] = {}
        self._port_added_callbacks: dict[int, GraphPortCallback] = {}
        self._port_removed_callbacks: dict[int, GraphPortCallback] = {}
        self._flush_outputs_callbacks: dict[int, FlushOutputsCallback] = {}

        # {node_name} -> (inputs, outputs), each {port_name} -> port: the
        # node's ports as the graph saw them last, to find what the node did
        # to its own port tables since (see "ports a node assigns itself")
        self._seen_ports: dict[
            str, tuple[dict[str, StaticTypeInputPort], dict[str, StaticTypeOutputPort]]
        ] = {}

        self._hidden = False
        self._hidden_changed_callbacks: dict[int, HiddenChangedCallback] = {}

        self._max_node_id = 0

    @property
    def nodes(self) -> dict[str, BaseNode]:
        return self._nodes

    @property
    def is_in_flow(self) -> bool:
        """Whether this graph is one of its flow's graphs.

        False while it is built: ``parent_flow`` is set then already (its
        nodes look other graphs up through it), but the flow does not hold
        it yet, and it may be a new definition of a graph the flow holds
        under the same name.
        """
        flow = self.parent_flow
        return flow is not None and flow.get_graph(self.name) is self

    def referenced_graph_names(self) -> list[str]:
        """The graphs this graph's nodes refer to now, each once, in the nodes' order."""
        names: list[str] = []
        for node in self._referrers.values():
            for name in node.referenced_graph_names():
                if name not in names:
                    names.append(name)
        return names

    def finalize(self):
        """Finalize every node (await ``wait_finalized`` for their ends).

        A node whose finalize() raises does not keep the others from being
        finalized: the first error is raised when the graph is through.
        """
        failed: Exception | None = None
        for node in self._nodes.values():
            try:
                node._do_finalize()
            except Exception as e:
                failed = failed or e
        if failed is not None:
            raise failed

    async def wait_finalized(self):
        """Return when every node has ended what its finalize() told to stop
        (every node is waited for; the first error a wait raised is raised
        then)."""
        failed: Exception | None = None
        for node in self._nodes.values():
            try:
                await node.wait_finalized()
            except Exception as e:
                failed = failed or e
        if failed is not None:
            raise failed

    def _on_output(self, port: StaticTypeOutputPort, values: list[PortValue]):
        # NOTE: Implement the logic in inherited classes
        pass

    def flush_outputs(self):
        """Commit buffered graph outputs. No-op here; subclasses override.

        Propagation between nodes is synchronous via port subscriptions
        and never depends on this call.

        The origin rule: each dispatch cascade is committed exactly once,
        by the code that originated it:

        - Configuration calls MAY make nodes emit: set_properties (node
          and graph), a flow's add_graph() (a GraphProxyNode passes the
          latest values on), activate(), notify_graph_loaded(). The caller
          (API handler, loader) flushes once after its batch; nodes do not
          flush on these paths.
        - Injecting external values (e.g. a WebSocket input handler):
          flush after dispatching.
        - Async callbacks inside nodes (timers, call_soon, devices): the
          node flushes right after dispatching — no caller exists.
        - Dispatching into another graph: flush that graph
          (GraphProxyNode).

        Nodes reacting to an in-flight dispatch never call this.
        """
        # NOTE: Implement the logic in inherited classes
        pass

    @property
    def max_node_id(self):
        return self._max_node_id

    @property
    def persist(self):
        return self._persist

    def set_persist(self, persist: TPersist):
        self._persist = persist

    def set_parent_flow(self, flow: "BaseNodeFlow | None"):
        """Set the flow this graph belongs to."""
        self.parent_flow = flow

    def subscribe_properties_changed(
        self, key: int, callback: PropertiesChangedCallback
    ):
        """Register a callback fired by set_properties with the accepted
        change dict (unknown keys are dropped before callbacks fire, so the
        notified change set always equals the applied change set).

        Contract: the callback must not raise — handle domain errors
        inside it (see GraphPropertiesChangedNode) — and must not add or
        remove properties-changed subscriptions, since set_properties
        iterates the subscription dict directly.
        """
        self._properties_changed_callbacks[key] = callback

    def unsubscribe_properties_changed(self, key: int):
        del self._properties_changed_callbacks[key]

    @property
    def hidden(self) -> bool:
        """Whether the graph is marked hidden: only clients with full access
        see inside it. False unless who holds the graph says otherwise
        (``set_hidden``): a graph that is not stored is not hidden."""
        return self._hidden

    def set_hidden(self, hidden: bool):
        """Set the mark (for who holds the graph, not for its nodes). When it
        changes, the callbacks are called here, before this returns."""
        hidden = bool(hidden)
        if hidden == self._hidden:
            return
        self._hidden = hidden
        for callback in list(self._hidden_changed_callbacks.values()):
            callback(hidden)

    def subscribe_hidden_changed(self, key: int, callback: HiddenChangedCallback):
        """Register a callback called with the new mark when ``hidden``
        changes while the graph runs (not for the value the graph is built
        with: read ``hidden`` in ``activate``). It is called in the same step
        as the mark changes. Contract: the callback must not raise."""
        self._hidden_changed_callbacks[key] = callback

    def unsubscribe_hidden_changed(self, key: int):
        """(A key that is not registered is ignored: ``finalize`` may come
        without ``activate``.)"""
        self._hidden_changed_callbacks.pop(key, None)

    def subscribe_graph_loaded(self, key: int, callback: GraphLoadedCallback):
        """Register a callback fired by notify_graph_loaded (the graph's
        nodes are activated).

        Contract (as subscribe_properties_changed): nothing the callback sets
        off adds or removes graph-loaded subscriptions of this graph (a node
        that subscribes is not added or removed while they are told).
        """
        self._graph_loaded_callbacks[key] = callback

    def unsubscribe_graph_loaded(self, key: int):
        del self._graph_loaded_callbacks[key]

    def subscribe_graph_added(self, key: int, callback: GraphAddedCallback):
        """Register a callback fired when this graph becomes one of its flow's
        graphs (BaseNodeFlow.add_graph), before its nodes are activated.

        From then on the graph may exchange values with the other graphs of
        the flow; while it is built it must not (a definition is also built
        only to see whether it builds, beside the graph that runs).

        Contract (as subscribe_properties_changed): nothing the callback sets
        off adds or removes graph-added subscriptions of this graph. An error
        the callback raises stops the graph from being added.
        """
        self._graph_added_callbacks[key] = callback

    def unsubscribe_graph_added(self, key: int):
        del self._graph_added_callbacks[key]

    def notify_graph_added(self):
        for callback in self._graph_added_callbacks.values():
            callback(self)

    def subscribe_port_added(self, key: int, callback: GraphPortCallback):
        """Register a callback fired after a port of the graph itself (not of
        a node) was added, with that port: for who mirrors the graph's ports.

        Contract (as subscribe_properties_changed): the callback must not
        add or remove port-added subscriptions of this graph.
        """
        self._port_added_callbacks[key] = callback

    def unsubscribe_port_added(self, key: int):
        del self._port_added_callbacks[key]

    def subscribe_port_removed(self, key: int, callback: GraphPortCallback):
        """Register a callback fired after a port of the graph itself was
        removed, with that port (same contract as subscribe_port_added)."""
        self._port_removed_callbacks[key] = callback

    def unsubscribe_port_removed(self, key: int):
        del self._port_removed_callbacks[key]

    def subscribe_flush_outputs(self, key: int, callback: FlushOutputsCallback):
        self._flush_outputs_callbacks[key] = callback

    def unsubscribe_flush_outputs(self, key: int):
        del self._flush_outputs_callbacks[key]

    def notify_graph_loaded(self):
        for callback in self._graph_loaded_callbacks.values():
            callback(self)

    def set_properties(self, properties: dict[str, PropertyDataType]):
        if not properties.keys() <= self.properties.keys():
            unknown = sorted(properties.keys() - self.properties.keys())
            logger.warning(
                f"{self.name}: ignoring unknown graph property keys: {unknown}"
            )
            properties = {
                k: v for k, v in properties.items() if k in self.properties
            }
            if not properties:
                return

        # Callbacks must not raise nor (un)subscribe — see
        # subscribe_properties_changed.
        for callback in self._properties_changed_callbacks.values():
            callback(properties)

        self.properties.update(properties)

        if self._persist is not None:
            self._persist.update_graph_properties(self.properties)

    def add_input_port(self, port: StaticTypeInputPort):
        port_name = port.name
        if port_name in self.inputs:
            raise ValueError("Port name already exists")

        if (last_number := extract_last_number(port_name)) is not None:
            self._max_node_id = max(self._max_node_id, last_number)

        self.inputs[port_name] = port

        if self._persist is not None:
            self._persist.add_input_port(port)
        for callback in self._port_added_callbacks.values():
            callback(port)

    def remove_input_port(self, port_name: str):
        if port_name not in self.inputs:
            return

        self.disconnect_all_from_input(port_name)
        port = self.inputs.pop(port_name)

        if self._persist is not None:
            self._persist.remove_input_port(port_name)
        for callback in self._port_removed_callbacks.values():
            callback(port)

    def add_output_port(self, port: StaticTypeOutputPort):
        port_name = port.name
        if port_name in self.outputs:
            raise ValueError("Port name already exists")

        if (last_number := extract_last_number(port_name)) is not None:
            self._max_node_id = max(self._max_node_id, last_number)

        self.outputs[port_name] = port
        port.subscribe(id(self), lambda data: self._on_output(port, data))

        if self._persist is not None:
            self._persist.add_output_port(port)
        for callback in self._port_added_callbacks.values():
            callback(port)

    def remove_output_port(self, port_name: str):
        if port_name not in self.outputs:
            return

        self.disconnect_all_from_output(port_name)
        port = self.outputs.pop(port_name)

        if self._persist is not None:
            self._persist.remove_output_port(port_name)
        for callback in self._port_removed_callbacks.values():
            callback(port)

    def add_node(self, node: BaseNode):
        node_name = node.name
        if node_name in self._nodes:
            raise ValueError("Node name already exists")

        if (last_number := extract_last_number(node_name)) is not None:
            self._max_node_id = max(self._max_node_id, last_number)

        self._nodes[node_name] = node
        node_class = type(node)
        refers = _REFERRING_CLASSES.get(node_class)
        if refers is None:
            refers = _REFERRING_CLASSES[node_class] = issubclass(node_class, GraphReferrer)
        if refers:
            self._referrers[node_name] = node
        node.set_parent_graph(self)
        self._seen_ports[node_name] = (dict(node.inputs), dict(node.outputs))

        if self._persist is not None:
            self._persist.add_node(node)

    def remove_node(self, name: str):
        node = self._nodes.get(name)
        if node is None:
            return

        # Its edges go, the invalid ones too: at the ports it has, then at the
        # keys kept of ports or values it does not have, then at the ports the
        # graph saw last (the node may have taken one out of its tables without
        # reporting it). An edge leaves the other end's list as it goes, so one
        # from the node to itself is met once
        prefix = name + "."
        dropped = False
        for port_name in node.outputs:
            dropped |= self._drop_edges_from(prefix + port_name)
        for port_name, port in node.inputs.items():
            whole_port = prefix + port_name
            dropped |= self._drop_edges_into(whole_port)
            for value_index in range(len(port.value_type_list)):
                dropped |= self._drop_edges_into(f"{whole_port}.{value_index}")
        self.missing_input_flags.pop(name, None)
        missing = self._missing_port_keys.pop(name, None)
        if missing is not None:
            for key in missing.outputs:
                dropped |= self._drop_edges_from(key)
            for key in missing.inputs:
                dropped |= self._drop_edges_into(key)
        seen = self._seen_ports.pop(name, None)
        if seen is not None:
            for port_name in seen[1]:
                dropped |= self._drop_edges_from(prefix + port_name)
            for port_name, port in seen[0].items():
                whole_port = prefix + port_name
                dropped |= self._drop_edges_into(whole_port)
                for value_index in range(len(port.value_type_list)):
                    dropped |= self._drop_edges_into(f"{whole_port}.{value_index}")
        if dropped and self._persist is not None:
            self._persist.update_edges(self._edges)

        node._do_finalize()
        self._nodes.pop(name)
        self._referrers.pop(name, None)
        if self._persist is not None:
            self._persist.remove_node(name)

    def get_node(self, name: str):
        return self._nodes.get(name)

    def get_node_names(self):
        return self._nodes.keys()

    def get_edges(self):
        return self._edges.keys()

    @staticmethod
    def _parse_port_value_name(value_name: str):
        parts = value_name.split(".")

        if len(parts) == 1:
            return parts[0], None
        elif len(parts) == 2:
            # As a number is written: 0, 1, 12 (not 01, -1, +1 or " 1"): the
            # edge's key is the index's key, and a key is looked up as written
            value_index = _VALUE_INDEXES.get(parts[1])
            if value_index is None:
                index = parts[1]
                if not (index.isascii() and index.isdigit()) or index[0] == "0":
                    raise ValueError(f"Invalid port index: {index}")
                value_index = int(index)  # (beyond the table)
            return parts[0], value_index
        else:
            raise ValueError(f"Invalid port value_name format: {value_name}")

    # -- edges ---------------------------------------------------------------------------
    #
    # An edge is a record ((source key, target key) -> Edge) and, while it is
    # valid, a callback on its source port (keyed by the target port's id) that
    # delivers into the target port. An invalid edge is a record only: wiring
    # that is kept while it cannot deliver (a port is not there, or the types
    # do not fit).

    def _edge_source_port(self, edge_key: tuple[str, str]) -> StaticTypePort:
        """The port an edge takes its values from. KeyError when it is not there."""
        node_name, port_name = edge_key[0].split(".", 1)
        if node_name == "":
            return self.inputs[port_name]
        return self._nodes[node_name].outputs[port_name]

    def _edge_target_port(
        self, edge_key: tuple[str, str]
    ) -> tuple[StaticTypePort, int | None]:
        """The port an edge delivers into, and which of its values it feeds
        (None: the whole port; an output of the graph is fed as a whole only).
        KeyError when the port is not there."""
        node_name, value_name = edge_key[1].split(".", 1)
        if node_name == "":
            return self.outputs[value_name], None
        port_name, value_index = self._parse_port_value_name(value_name)
        return self._nodes[node_name].inputs[port_name], value_index

    @staticmethod
    def _make_edge_callback(
        source_port: StaticTypePort, target_port: StaticTypePort, value_index: int | None
    ) -> PortCallback | None:
        """What an edge does with the values of its source port: the complete
        "values arrived" behavior (cast the values where the types differ,
        then deliver into the target port). It is subscribed to the source
        port, and also called to pass the source's latest values on when the
        edge is made. None when the ports cannot be connected.
        """
        if value_index is None:
            if not port_is_connectable(source_port, target_port):
                return None
            return make_edge_dispatch(source_port, target_port) or target_port.dispatch
        if value_index >= len(
            target_port.value_type_list
        ) or not port_is_connectable_with_index(source_port, target_port, value_index):
            return None
        return make_index_dispatch(source_port, target_port, value_index) or (
            lambda values, index=value_index: target_port.receive_value_with_index(
                index, values
            )
        )

    # Dropping the edges at one end: the end's list leaves its index whole,
    # and each edge leaves the other end's list and its record (a delivering
    # one unsubscribes). Whether there was one (who drops writes the edges
    # once, when done).

    def _drop_edges_from(self, source_key: str) -> bool:
        edge_keys = self._source_port_to_edges.pop(source_key, None)
        if not edge_keys:
            return False
        edges = self._edges
        target_index = self._target_port_to_edges
        for edge_key in edge_keys:
            edge = edges.pop(edge_key)
            if edge.source is not None:
                edge.source.unsubscribe(id(edge.target))
            target_index[edge_key[1]].remove(edge_key)
        return True

    def _drop_edges_into(self, target_key: str) -> bool:
        edge_keys = self._target_port_to_edges.pop(target_key, None)
        if not edge_keys:
            return False
        edges = self._edges
        source_index = self._source_port_to_edges
        for edge_key in edge_keys:
            edge = edges.pop(edge_key)
            if edge.source is not None:
                edge.source.unsubscribe(id(edge.target))
            source_index[edge_key[0]].remove(edge_key)
        return True

    def _find_edges_into_node_input(
        self, node_name: str, node_port_name: str, value_count: int
    ) -> list[tuple[str, str]]:
        """The edges into a node's input port: into the whole port, then into
        each of its first ``value_count`` values (an edge into a value beyond
        them cannot deliver). A new list."""
        whole_port = f"{node_name}.{node_port_name}"
        index = self._target_port_to_edges
        edge_keys = list(index.get(whole_port, ()))
        for value_index in range(value_count):
            edge_keys += index.get(f"{whole_port}.{value_index}", ())
        return edge_keys

    # The three kinds of edge have a function each (connect and disconnect):
    # each takes the names of its own kind of ends and looks its ports up
    # directly. An edge from an input of the graph to an output of the graph
    # is not one of them.

    def connect_input_to_node(
        self, input_port_name: str, node_name: str, node_port_value_name: str
    ):
        node_port_name, value_index = self._parse_port_value_name(node_port_value_name)
        input_port = self.inputs[input_port_name]
        node_port = self._nodes[node_name].inputs[node_port_name]

        source_key = f".{input_port_name}"
        target_key = f"{node_name}.{node_port_value_name}"
        edge_key = (source_key, target_key)
        if edge_key in self._edges:
            raise ValueError("Edge already exists")
        if input_port.has_callback(id(node_port)):
            raise ValueError(f"Port is already connected: {source_key} -> {target_key}")

        # edge_cb is the complete "values arrived" behavior for this edge
        # (cast slots when needed, then deliver into the node port). It is
        # both subscribed and used for the connect-time replay below.
        if value_index is None:
            if not port_is_connectable(input_port, node_port):
                raise ValueError(f"Port is not connectable: {source_key} -> {target_key}")
            edge_cb = make_edge_dispatch(input_port, node_port) or node_port.dispatch
        else:
            if value_index >= len(node_port.value_type_list) or not port_is_connectable_with_index(
                input_port, node_port, value_index
            ):
                raise ValueError(f"Port is not connectable: {source_key} -> {target_key}")
            edge_cb = make_index_dispatch(input_port, node_port, value_index) or (
                lambda values, index=value_index: node_port.receive_value_with_index(index, values)
            )
        input_port.subscribe(id(node_port), edge_cb)

        self._edges[edge_key] = Edge(input_port, node_port, value_index)
        self._source_port_to_edges.setdefault(source_key, []).append(edge_key)
        self._target_port_to_edges.setdefault(target_key, []).append(edge_key)

        # An edge that is made passes the latest values of its source on
        if input_port.current_values is not None:
            edge_cb(input_port.current_values)
            self.flush_outputs()

        if self._persist is not None:
            self._persist.update_edges(self._edges)

    def disconnect_input_to_node(
        self, input_port_name: str, node_name: str, node_port_value_name: str
    ):
        edge_key = (f".{input_port_name}", f"{node_name}.{node_port_value_name}")
        edge = self._edges.pop(edge_key)
        if edge.source is not None:  # (an invalid edge has no callback)
            edge.source.unsubscribe(id(edge.target))
        self._source_port_to_edges[edge_key[0]].remove(edge_key)
        self._target_port_to_edges[edge_key[1]].remove(edge_key)

        if self._persist is not None:
            self._persist.update_edges(self._edges)

    def disconnect_all_from_input(self, input_port_name: str):
        if self._drop_edges_from(f".{input_port_name}") and self._persist is not None:
            self._persist.update_edges(self._edges)

    def disconnect_all_from_output(self, output_port_name: str):
        if self._drop_edges_into(f".{output_port_name}") and self._persist is not None:
            self._persist.update_edges(self._edges)

    def connect_node_to_output(
        self, node_name: str, node_port_name: str, output_port_name: str
    ):
        node_port = self._nodes[node_name].outputs[node_port_name]
        output_port = self.outputs[output_port_name]  # (fed as a whole: no value index)

        source_key = f"{node_name}.{node_port_name}"
        target_key = f".{output_port_name}"
        edge_key = (source_key, target_key)
        if edge_key in self._edges:
            raise ValueError("Edge already exists")  # (the only record that joins the two ports)
        if not port_is_connectable(node_port, output_port):
            raise ValueError(f"Port is not connectable: {source_key} -> {target_key}")
        edge_cb = make_edge_dispatch(node_port, output_port) or output_port.dispatch
        node_port.subscribe(id(output_port), edge_cb)

        self._edges[edge_key] = Edge(node_port, output_port)
        self._source_port_to_edges.setdefault(source_key, []).append(edge_key)
        self._target_port_to_edges.setdefault(target_key, []).append(edge_key)

        if node_port.current_values is not None:
            edge_cb(node_port.current_values)
            self.flush_outputs()

        if self._persist is not None:
            self._persist.update_edges(self._edges)

    def disconnect_node_to_output(
        self, node_name: str, node_port_name: str, output_port_name: str
    ):
        edge_key = (f"{node_name}.{node_port_name}", f".{output_port_name}")
        edge = self._edges.pop(edge_key)
        if edge.source is not None:
            edge.source.unsubscribe(id(edge.target))
        self._source_port_to_edges[edge_key[0]].remove(edge_key)
        self._target_port_to_edges[edge_key[1]].remove(edge_key)

        if self._persist is not None:
            self._persist.update_edges(self._edges)

    def connect_nodes(
        self,
        output_node_name: str,
        output_port_name: str,
        input_node_name: str,
        input_port_value_name: str,
    ):
        in_port_name, value_index = self._parse_port_value_name(input_port_value_name)
        out_port = self._nodes[output_node_name].outputs[output_port_name]
        in_port = self._nodes[input_node_name].inputs[in_port_name]

        source_key = f"{output_node_name}.{output_port_name}"
        target_key = f"{input_node_name}.{input_port_value_name}"
        edge_key = (source_key, target_key)
        if edge_key in self._edges:
            raise ValueError("Edge already exists")
        if out_port.has_callback(id(in_port)):
            raise ValueError(f"Port is already connected: {source_key} -> {target_key}")

        # (edge_cb as in connect_input_to_node)
        if value_index is None:
            if not port_is_connectable(out_port, in_port):
                raise ValueError(f"Port is not connectable: {source_key} -> {target_key}")
            edge_cb = make_edge_dispatch(out_port, in_port) or in_port.dispatch
        else:
            if value_index >= len(in_port.value_type_list) or not port_is_connectable_with_index(
                out_port, in_port, value_index
            ):
                raise ValueError(f"Port is not connectable: {source_key} -> {target_key}")
            edge_cb = make_index_dispatch(out_port, in_port, value_index) or (
                lambda values, index=value_index: in_port.receive_value_with_index(index, values)
            )
        out_port.subscribe(id(in_port), edge_cb)

        self._edges[edge_key] = Edge(out_port, in_port, value_index)
        self._source_port_to_edges.setdefault(source_key, []).append(edge_key)
        self._target_port_to_edges.setdefault(target_key, []).append(edge_key)

        if out_port.current_values is not None:
            edge_cb(out_port.current_values)
            self.flush_outputs()

        if self._persist is not None:
            self._persist.update_edges(self._edges)

    def disconnect_nodes(
        self,
        output_node_name: str,
        output_port_name: str,
        input_node_name: str,
        input_port_value_name: str,
    ):
        edge_key = (
            f"{output_node_name}.{output_port_name}",
            f"{input_node_name}.{input_port_value_name}",
        )
        edge = self._edges.pop(edge_key)
        if edge.source is not None:
            edge.source.unsubscribe(id(edge.target))
        self._source_port_to_edges[edge_key[0]].remove(edge_key)
        self._target_port_to_edges[edge_key[1]].remove(edge_key)

        if self._persist is not None:
            self._persist.update_edges(self._edges)

    def disconnect_all_from_node_input(self, node_name: str, node_port_name: str):
        """Drop every edge into a node's input port, the invalid ones too (the
        node takes the port away). The port may be gone already. The graph
        forgets the port: when the node reports, nothing is kept for it (a
        port it has under that name then is a port that came)."""
        node = self._nodes.get(node_name)
        if node is None:
            return
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[0].pop(node_port_name, None)
        flags = self.missing_input_flags.get(node_name)
        if flags:
            flags.pop(node_port_name, None)
            if not flags:
                del self.missing_input_flags[node_name]
        whole_port = f"{node_name}.{node_port_name}"
        port = node.inputs.get(node_port_name)
        dropped = False
        if port is not None:
            dropped |= self._drop_edges_into(whole_port)
            for value_index in range(len(port.value_type_list)):
                dropped |= self._drop_edges_into(f"{whole_port}.{value_index}")
        missing = self._missing_port_keys.get(node_name)
        if missing is not None and missing.inputs:
            # Edges into values the port does not have (or into the port that is gone)
            one_value = whole_port + "."
            at_port = [key for key in missing.inputs if key == whole_port or key.startswith(one_value)]
            if at_port:
                missing.inputs.difference_update(at_port)
                for key in at_port:
                    dropped |= self._drop_edges_into(key)
        if dropped and self._persist is not None:
            self._persist.update_edges(self._edges)

    def disconnect_all_from_node_output(self, node_name: str, node_port_name: str):
        """Drop every edge from a node's output port, the invalid ones too (the
        node takes the port away). The port may be gone already: then every
        edge from it is invalid. The graph forgets the port (as for an input)."""
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[1].pop(node_port_name, None)
        source_key = f"{node_name}.{node_port_name}"
        missing = self._missing_port_keys.get(node_name)
        if missing is not None:
            missing.outputs.discard(source_key)
        if (
            self._drop_edges_from(source_key)
            and self._persist is not None
        ):
            self._persist.update_edges(self._edges)

    # -- what a graph keeps for ports a node does not have -----------------------------
    #
    # A definition may name ports (or values) a node does not have: a plugin's
    # ports changed, the graph a node follows lost a port. The graph keeps
    # those parts of the definition in the node's place, as a rescue for when
    # the port is back, and the definition is not rewritten: the edges there
    # as invalid edges, and an input's dispatch flags (missing_input_flags).
    # Such a port comes about in three ways only, and there the graph keeps
    # the keys to find those edges again (_missing_port_keys), so that nothing
    # else has to look at every edge (a node that goes takes them with it):
    #
    # - an edge a loader cannot make (add_invalid_edge);
    # - a port that goes and whose edges nothing drops (keep_wiring_of_node_*);
    # - an input whose values become fewer (reconnect_edges_for_replaced_input).
    #
    # The keys are never too few, but may be more than are missing: a key
    # whose edge went since, a value that is back, or a port that came back
    # without the graph (a node assigns its own ports and has not reported it
    # yet). Who uses them looks again (is the port there, is the value).
    #
    # Among the edges of one source port, an edge that delivers again does so
    # as one connected at that moment (a port calls its subscribers in the
    # order they are held, and unsubscribing moves the last one into the gap):
    # the order of the definition is back when the graph is built again.

    def _invalidate_edges(self, edge_keys: Iterable[tuple[str, str]]):
        edges = self._edges
        for edge_key in edge_keys:
            edge = edges[edge_key]
            if edge.source is not None:
                edge.source.unsubscribe(id(edge.target))
                edge.source = edge.target = None

    def _reconnect_invalid_edges(self, edge_keys: Iterable[tuple[str, str]]):
        """Make the invalid edges among ``edge_keys`` deliver where they can
        (their ports are looked up: one may have come back). Each that is made
        passes the latest values of its source on."""
        edges = self._edges
        passed_on = False
        for edge_key in edge_keys:
            # (What a passed value sets off may drop an edge that is still to come)
            edge = edges.get(edge_key)
            if edge is None or edge.source is not None:
                continue
            try:
                source_port = self._edge_source_port(edge_key)
                target_port, value_index = self._edge_target_port(edge_key)
            except (KeyError, ValueError):
                continue  # a port is not there (or the key names no value)
            target_id = id(target_port)
            if source_port.has_callback(target_id):
                continue  # another edge joins the two ports already
            edge_cb = self._make_edge_callback(source_port, target_port, value_index)
            if edge_cb is None:
                continue
            source_port.subscribe(target_id, edge_cb)
            edge.source = source_port
            edge.target = target_port
            edge.value = value_index
            if source_port.current_values is not None:
                edge_cb(source_port.current_values)
                passed_on = True
        if passed_on:
            self.flush_outputs()

    def keep_wiring_of_node_input(self, node_name: str, node_port_name: str):
        """A node's input port is about to go and its wiring is kept: its
        edges stay as invalid edges (valid or not, whatever their other end),
        and the graph keeps their keys and the port's dispatch flags. Called
        while the port is still there."""
        self._keep_wiring_of_input_port(
            node_name, node_port_name, self._nodes[node_name].inputs[node_port_name]
        )

    def _keep_wiring_of_input_port(
        self, node_name: str, node_port_name: str, port: StaticTypeInputPort
    ):
        """(``port``: the port that goes, in the node's table or not any more.)"""
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[0].pop(node_port_name, None)
        edge_keys = self._find_edges_into_node_input(node_name, node_port_name, len(port.value_type_list))
        if edge_keys:
            self._invalidate_edges(edge_keys)
            missing = self._missing_port_keys[node_name]
            for edge_key in edge_keys:
                missing.inputs.add(edge_key[1])
        if any(port.dispatch_flags):
            # (The port goes: its list is handed over)
            self.missing_input_flags.setdefault(node_name, {})[node_port_name] = port.dispatch_flags

    def keep_wiring_of_node_output(self, node_name: str, node_port_name: str):
        """A node's output port goes and its wiring is kept: its edges stay as
        invalid edges and the graph keeps their key. (Its edges hold the port:
        the node's table is not read.)"""
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[1].pop(node_port_name, None)
        source_key = f"{node_name}.{node_port_name}"
        edge_keys = self._source_port_to_edges.get(source_key)
        if edge_keys:
            self._invalidate_edges(edge_keys)
            self._missing_port_keys[node_name].outputs.add(source_key)

    def restore_wiring_of_node_input(self, node_name: str, port: StaticTypeInputPort):
        """A node's input port came (back): it takes the dispatch flags kept
        for it when the number of values is the same, and the invalid edges
        into it deliver again where they can (each passes its source's latest
        values on). Called once the port is the node's."""
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[0][port.name] = port
        missing_flags = self.missing_input_flags.get(node_name)
        if missing_flags is not None:
            flags = missing_flags.pop(port.name, None)
            if not missing_flags:
                del self.missing_input_flags[node_name]
            if flags is not None and len(flags) == len(port.dispatch_flags):
                port.dispatch_flags = flags
        missing = self._missing_port_keys.get(node_name)
        if missing is None or not missing.inputs:
            return  # (an edge at a port the node did not have is kept with its key)
        # The keys at the port and at its values are not missing any more
        # (a key that writes a value otherwise, as "in.01", names none)
        value_count = len(port.value_type_list)
        whole_port = f"{node_name}.{port.name}"
        missing.inputs.discard(whole_port)
        for value_index in range(value_count):
            missing.inputs.discard(f"{whole_port}.{value_index}")
        self._reconnect_invalid_edges(
            self._find_edges_into_node_input(node_name, port.name, value_count)
        )

    def restore_wiring_of_node_output(self, node_name: str, port: StaticTypeOutputPort):
        """A node's output port came (back): the invalid edges from it deliver
        again where they can. Called once the port is the node's."""
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[1][port.name] = port
        missing = self._missing_port_keys.get(node_name)
        if missing is None or not missing.outputs:
            return  # (an edge from a port the node did not have is kept with its key)
        source_key = f"{node_name}.{port.name}"
        missing.outputs.discard(source_key)
        edge_keys = self._source_port_to_edges.get(source_key)
        if edge_keys:
            # (A copy: an edge made valid passes values on, and what that sets
            # off may add or drop edges of this port)
            self._reconnect_invalid_edges(list(edge_keys))

    def keep_missing_input_flags(self, node_name: str, port_name: str, flags: list[bool]):
        """Keep the dispatch flags a definition stores for an input port the
        node does not have (a loader): the port takes them when it comes (as
        restore_wiring_of_node_input). Flags that are all off are not kept,
        as they are not stored."""
        if any(flags):
            self.missing_input_flags.setdefault(node_name, {})[port_name] = list(flags)

    def disconnect_all_from_missing_node_ports(self, node_name: str):
        """Drop the edges at ports the node does not have, and the dispatch
        flags kept for them: for a change of the node's own setting (it follows
        something else now), whose wiring is not kept. The keys at the ports it
        has stay: the edges into values beyond them are a rescue, as at a load."""
        self.missing_input_flags.pop(node_name, None)
        missing = self._missing_port_keys.get(node_name)
        if missing is None:
            return
        node = self._nodes[node_name]
        start = len(node_name) + 1
        dropped = False
        for key in missing.outputs:
            if key[start:] not in node.outputs:
                dropped |= self._drop_edges_from(key)
        missing.outputs.clear()  # (an output has no values: none is missing at one it has)
        at_missing_ports = [key for key in missing.inputs if key[start:].partition(".")[0] not in node.inputs]
        if at_missing_ports:
            missing.inputs.difference_update(at_missing_ports)
            for key in at_missing_ports:
                dropped |= self._drop_edges_into(key)
        if dropped and self._persist is not None:
            self._persist.update_edges(self._edges)

    def reconnect_edges_for_replaced_input(
        self,
        node_name: str,
        old_port: StaticTypeInputPort,
        new_port: StaticTypeInputPort,
    ):
        """Re-evaluate all edges targeting this input port after type change.

        Compatible edges get re-subscribed to the new port.
        Incompatible edges are marked invalid (no callback, edge record preserved).
        The edges that deliver now are made first: an invalid edge is made only
        where no other edge joins the two ports. The keys into values the new
        port does not have are kept with the node. The edges themselves stay
        the same (a definition stores only their ends): nothing is written.
        """
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[0][new_port.name] = new_port
        new_count = len(new_port.value_type_list)
        new_id = id(new_port)
        whole_port = f"{node_name}.{old_port.name}"
        target_index = self._target_port_to_edges
        edges = self._edges
        waiting: list[tuple[tuple[str, str], int | None]] | None = None  # the invalid edges, made last
        for value_index in (None, *range(max(len(old_port.value_type_list), new_count))):
            key = whole_port if value_index is None else f"{whole_port}.{value_index}"
            edge_keys = target_index.get(key)
            if not edge_keys:
                continue
            if value_index is not None and value_index >= new_count:
                # A value the new port does not have: whatever the edges' sources
                self._missing_port_keys[node_name].inputs.add(key)
            for edge_key in edge_keys:
                edge = edges[edge_key]
                source_port = edge.source
                if source_port is None:
                    if waiting is None:
                        waiting = [(edge_key, value_index)]
                    else:
                        waiting.append((edge_key, value_index))
                    continue
                source_port.unsubscribe(id(edge.target))
                # (edge_cb as in connect_nodes)
                if value_index is None:
                    edge_cb = (
                        (make_edge_dispatch(source_port, new_port) or new_port.dispatch)
                        if port_is_connectable(source_port, new_port)
                        else None
                    )
                elif value_index < new_count and port_is_connectable_with_index(source_port, new_port, value_index):
                    edge_cb = make_index_dispatch(source_port, new_port, value_index) or (
                        lambda values, index=value_index: new_port.receive_value_with_index(index, values)
                    )
                else:
                    edge_cb = None
                if edge_cb is None:
                    edge.source = edge.target = None
                else:
                    source_port.subscribe(new_id, edge_cb)
                    edge.target = new_port
        if waiting:
            for edge_key, value_index in waiting:
                try:
                    source_port = self._edge_source_port(edge_key)
                except (KeyError, ValueError):
                    continue  # its source is not there (or its key names none)
                if source_port.has_callback(new_id):
                    continue  # another edge joins the two ports already
                edge_cb = self._make_edge_callback(source_port, new_port, value_index)
                if edge_cb is not None:
                    source_port.subscribe(new_id, edge_cb)
                    edge = edges[edge_key]
                    edge.source = source_port
                    edge.target = new_port
                    edge.value = value_index

    def reconnect_edges_for_replaced_output(
        self,
        node_name: str,
        old_port: StaticTypeOutputPort,
        new_port: StaticTypeOutputPort,
    ):
        """Re-evaluate all edges sourced from this output port after type change.

        Compatible edges get re-subscribed from the new port.
        Incompatible edges are marked invalid (no callback, edge record preserved).
        The same order and rule as for a replaced input; nothing is written.
        """
        seen = self._seen_ports.get(node_name)
        if seen is not None:
            seen[1][new_port.name] = new_port
        edges = self._edges
        delivering: list[tuple[str, str]] = []
        waiting: list[tuple[str, str]] | None = None
        for edge_key in self._source_port_to_edges.get(f"{node_name}.{old_port.name}", ()):
            if edges[edge_key].source is not None:
                delivering.append(edge_key)
            elif waiting is None:
                waiting = [edge_key]
            else:
                waiting.append(edge_key)
        for edge_key in delivering + waiting if waiting else delivering:
            edge = edges[edge_key]
            target_port = edge.target
            if edge.source is not None:
                value_index = edge.value
                old_port.unsubscribe(id(target_port))
                edge.source = edge.target = None
            else:
                # (Looked up as values are written: an invalid edge's key may name
                # no port or no value, and an output of the graph is fed as a whole)
                try:
                    target_port, value_index = self._edge_target_port(edge_key)
                except (KeyError, ValueError):
                    continue
                if new_port.has_callback(id(target_port)):
                    continue  # another edge joins the two ports already
            # (edge_cb as in connect_nodes; the target port bound, not the loop's)
            if value_index is None:
                edge_cb = (
                    (make_edge_dispatch(new_port, target_port) or target_port.dispatch)
                    if port_is_connectable(new_port, target_port)
                    else None
                )
            elif value_index < len(target_port.value_type_list) and port_is_connectable_with_index(
                new_port, target_port, value_index
            ):
                edge_cb = make_index_dispatch(new_port, target_port, value_index) or (
                    lambda values, port=target_port, index=value_index: port.receive_value_with_index(index, values)
                )
            else:
                edge_cb = None
            if edge_cb is not None:
                new_port.subscribe(id(target_port), edge_cb)
                edge.source = new_port
                edge.target = target_port
                edge.value = value_index

    def add_invalid_edge(self, source_key: str, target_key: str):
        """Keep an edge that cannot be made (a loader): a record without a
        callback, an invalid edge. A key at a node is kept with it where
        something is missing: the node, the port, or a value (a key that names
        a value is kept whatever it names: the number is not read). See "what
        a graph keeps for ports a node does not have". Keys of any form are
        taken: nothing raises."""
        edge_key = (source_key, target_key)
        if edge_key in self._edges:
            return

        self._edges[edge_key] = Edge()
        self._source_port_to_edges.setdefault(source_key, []).append(edge_key)
        self._target_port_to_edges.setdefault(target_key, []).append(edge_key)

        # (A key of the graph's own ports, or one that names no node, is kept with no node)
        node_name, dot, place = source_key.partition(".")
        if dot and node_name:
            node = self._nodes.get(node_name)
            if node is None or place not in node.outputs:
                self._missing_port_keys[node_name].outputs.add(source_key)
        node_name, dot, place = target_key.partition(".")
        if dot and node_name:
            node = self._nodes.get(node_name)
            port_name, value_dot, _ = place.partition(".")
            if node is None or value_dot or port_name not in node.inputs:
                self._missing_port_keys[node_name].inputs.add(target_key)

        if self._persist is not None:
            self._persist.update_edges(self._edges)

    # -- ports a node assigns itself ---------------------------------------------------
    #
    # A node's port tables (inputs, outputs) are plain dicts: a node that
    # assigns to them does not tell the graph, and the edges at a port it took
    # out or exchanged still hold the old port. The graph keeps the ports it
    # saw last for each node (_seen_ports: written when the node is added and
    # by every function here that gives, takes or replaces a port) and looks
    # again when the node reports a change (notify_node_updated,
    # notify_properties_changed). What it finds is handled as if the node had
    # called the function for it: a port that went keeps its wiring
    # (keep_wiring_of_node_*), another port under a name has its edges
    # re-evaluated (reconnect_edges_for_replaced_*), a port that came takes its
    # wiring back (restore_wiring_of_node_*). So an edge that is reported
    # valid delivers between the ports its nodes have now. A node that wants
    # the edges gone drops them itself before it reports
    # (disconnect_all_from_node_input / _output): the graph forgets the port
    # there, so nothing is kept for it, its dispatch flags neither.

    def _review_node_ports(self, node: BaseNode):
        """Bring the edges at a node's ports in line with its port tables.
        When nothing changed this costs one look at each of its ports (no
        edge is looked at)."""
        node_name = node.name
        seen = self._seen_ports.get(node_name)
        if seen is None or self._nodes.get(node_name) is not node:
            return
        seen_inputs, seen_outputs = seen
        inputs, outputs = node.inputs, node.outputs
        if len(inputs) == len(seen_inputs) and len(outputs) == len(seen_outputs):
            for port_name, port in inputs.items():
                if seen_inputs.get(port_name) is not port:
                    break
            else:
                for port_name, port in outputs.items():
                    if seen_outputs.get(port_name) is not port:
                        break
                else:
                    return

        # What changed is listed first: handling one writes _seen_ports, and
        # an edge that delivers again passes a value on (which may set off
        # anything). The ports that went, then the exchanged ones, then the
        # ones that came: an edge is not made at a port that is about to go
        gone_inputs = [(name, port) for name, port in seen_inputs.items() if name not in inputs]
        gone_outputs = [name for name in seen_outputs if name not in outputs]
        exchanged_inputs = [
            (seen_inputs[name], port)
            for name, port in inputs.items()
            if name in seen_inputs and seen_inputs[name] is not port
        ]
        exchanged_outputs = [
            (seen_outputs[name], port)
            for name, port in outputs.items()
            if name in seen_outputs and seen_outputs[name] is not port
        ]
        new_inputs = [(name, port) for name, port in inputs.items() if name not in seen_inputs]
        new_outputs = [(name, port) for name, port in outputs.items() if name not in seen_outputs]

        for port_name, port in gone_inputs:
            self._keep_wiring_of_input_port(node_name, port_name, port)
        for port_name in gone_outputs:
            self.keep_wiring_of_node_output(node_name, port_name)
        for old_input, new_input in exchanged_inputs:
            self.reconnect_edges_for_replaced_input(node_name, old_input, new_input)
        for old_output, new_output in exchanged_outputs:
            self.reconnect_edges_for_replaced_output(node_name, old_output, new_output)
        # (Seen before its wiring is restored: a value passed on may come back here)
        for port_name, port in new_inputs:
            seen_inputs[port_name] = port
        for port_name, port in new_outputs:
            seen_outputs[port_name] = port
        for _, port in new_inputs:
            self.restore_wiring_of_node_input(node_name, port)
        for _, port in new_outputs:
            self.restore_wiring_of_node_output(node_name, port)

    def notify_node_updated(self, node: BaseNode):
        """A node reports that it changed (its ports, its properties): the
        edges at its ports are brought in line with the ports it has now, and
        the node is written."""
        self._review_node_ports(node)
        if self._persist is None:
            return

        self._persist.update_node(node)

    def notify_properties_changed(self, node: BaseNode):
        """A node reports that its properties changed. Its ports are looked at
        as for ``notify_node_updated``: a property may have changed them."""
        self._review_node_ports(node)
        if self._persist is None:
            return

        self._persist.update_properties(node)


# A node gives and takes its ports while its graph runs with the four
# functions below: a port that goes leaves its wiring as invalid edges, and
# takes it back when it comes (see "what a graph keeps for ports a node does
# not have"). It makes no difference why the port goes: something outside the
# graph (the graph a node follows lost a port) or the node's own setting (a
# property says how many ports it has). A node that wants the edges of a port
# gone with it drops them instead (BaseNodeGraph.disconnect_all_from_node_input
# / _output). A node that assigns to ``inputs`` / ``outputs`` itself gets the
# same as with these functions once it reports the change (see "ports a node
# assigns itself").


def add_node_input_port(node: BaseNode, new_input: StaticTypeInputPort):
    """Give a node an input port while its graph runs: it takes the dispatch
    flags kept for it, and the invalid edges into it deliver again where they
    can."""
    node.inputs[new_input.name] = new_input

    if node.parent_graph is not None:
        node.parent_graph.restore_wiring_of_node_input(node.name, new_input)


def remove_node_input_port(node: BaseNode, port_name: str):
    """Take an input port from a node while its graph runs: its edges stay as
    invalid edges, its dispatch flags are kept (see ``add_node_input_port``)."""
    if node.parent_graph is not None:
        node.parent_graph.keep_wiring_of_node_input(node.name, port_name)

    del node.inputs[port_name]


def add_node_output_port(node: BaseNode, new_output: StaticTypeOutputPort):
    """Give a node an output port while its graph runs: the invalid edges from
    it deliver again where they can."""
    node.outputs[new_output.name] = new_output

    if node.parent_graph is not None:
        node.parent_graph.restore_wiring_of_node_output(node.name, new_output)


def remove_node_output_port(node: BaseNode, port_name: str):
    """Take an output port from a node while its graph runs: its edges stay
    as invalid edges (see ``add_node_output_port``)."""
    if node.parent_graph is not None:
        node.parent_graph.keep_wiring_of_node_output(node.name, port_name)

    del node.outputs[port_name]


def replace_node_input_port(
    node: BaseNode,
    old_input: StaticTypeInputPort,
    new_input: StaticTypeInputPort,
    port_callback: PortCallback | None = None,
):
    """Put ``new_input`` in the place of ``old_input`` (its types changed).

    The edges are re-evaluated for the new types, and the dispatch flags are
    kept when the number of values is the same: they are a setting of the
    port, not of its types.
    """
    if old_input.has_callback(id(node)):
        old_input.unsubscribe(id(node))

    if len(new_input.dispatch_flags) == len(old_input.dispatch_flags):
        new_input.dispatch_flags = old_input.dispatch_flags  # (the old port goes: its list is handed over)

    if node.parent_graph is not None:
        node.parent_graph.reconnect_edges_for_replaced_input(
            node.name, old_input, new_input
        )

    if port_callback is not None:
        new_input.subscribe(id(node), port_callback)

    node.inputs[new_input.name] = new_input


def replace_node_output_port(
    node: BaseNode,
    old_output: StaticTypeOutputPort,
    new_output: StaticTypeOutputPort,
    port_callback: PortCallback | None = None,
):
    if old_output.has_callback(id(node)):
        old_output.unsubscribe(id(node))

    if node.parent_graph is not None:
        node.parent_graph.reconnect_edges_for_replaced_output(
            node.name, old_output, new_output
        )

    if port_callback is not None:
        new_output.subscribe(id(node), port_callback)

    node.outputs[new_output.name] = new_output


TGraph = TypeVar("TGraph", bound=BaseNodeGraph)


class GraphReferrer(ABC):
    """The interface of a node that refers to other graphs of its flow.

    An interface only: abstract methods, no state and no behavior. A node
    class takes its behavior from one base (BaseNode) and may implement
    interfaces like this one beside it: ``class X(BaseNode, GraphReferrer)``.

    The flow asks the nodes that implement it, and no other node (a graph
    knows them from when they are added). A node answers with what it refers
    to now.
    """

    @abstractmethod
    def referenced_graph_names(self) -> tuple[str, ...]:
        """The names of the graphs this node refers to now."""
        pass


# {node class} -> whether it is a GraphReferrer: asked once per class (an
# ABC answers isinstance slowly, and every node a graph adds is asked)
_REFERRING_CLASSES: dict[type, bool] = {}


class BaseNodeFlow(Generic[TGraph]):
    """A named collection of graphs — the container level above the graph.

    Graphs added here receive a ``parent_flow`` back-reference, making the
    flow the resolution scope for graph-to-graph references. Holds only the
    in-memory collection and its lifecycle; insertion order is preserved.

    References (the nodes that are a ``GraphReferrer``): a graph runs only
    while the graphs it refers to run, and those are not exchanged under it.

    - A reference is looked up with ``require_referenced_graph``: the graph
      is in the flow, and referring to it makes no cycle. ``add_graph`` looks
      up every reference of the graph it adds.
    - Who stops a graph asks ``find_referrers`` first: a graph others refer
      to is not taken away under them.
    - ``finalize`` ends a graph before the graphs it refers to.

    ``add_graph`` and ``remove_graph`` do what they are told: keeping the
    order (referred graphs are added first and removed last) is the caller's.
    """

    def __init__(self) -> None:
        self._graphs: dict[str, TGraph] = {}

    @property
    def graphs(self) -> dict[str, TGraph]:
        return self._graphs

    @property
    def graph_names(self) -> KeysView[str]:
        return self._graphs.keys()

    def get_graph(self, name: str) -> TGraph | None:
        return self._graphs.get(name)

    def add_graph(self, graph: TGraph) -> None:
        """Add a graph to this flow, keyed by ``graph.name``.

        Every graph the graph's nodes refer to is looked up first
        (``require_referenced_graph``: in the flow, and no cycle), whatever
        kind of node refers. Then sets the graph's ``parent_flow``
        back-reference and tells the graph (``notify_graph_added``: from here
        on it exchanges values with the other graphs). Duplicate names raise
        ValueError.

        When a reference does not hold, or telling the graph raises (a node
        fails on a value passed to it), the graph is not added and the error
        is raised: it is the caller's again, as a graph that was built and
        not added, to be finalized.
        """
        if graph.name in self._graphs:
            raise ValueError(f"Graph name already exists in flow: {graph.name}")
        for name in graph.referenced_graph_names():
            self.require_referenced_graph(graph.name, name)
        self._graphs[graph.name] = graph
        graph.set_parent_flow(self)
        try:
            graph.notify_graph_added()
        except Exception:
            del self._graphs[graph.name]
            raise

    def remove_graph(self, name: str) -> TGraph | None:
        """Remove a graph by name, finalizing it and clearing parent_flow.

        Returns the removed graph, or None if the name is unknown. Await the
        graph's ``wait_finalized`` before starting what may need what its
        nodes held.
        """
        graph = self._graphs.pop(name, None)
        if graph is None:
            return None
        graph.finalize()
        graph.set_parent_flow(None)
        return graph

    def finalize(self) -> None:
        """Finalize every graph, a graph before the graphs it refers to."""
        references = {
            name: graph.referenced_graph_names()
            for name, graph in self._graphs.items()
        }
        remaining = dict(self._graphs)
        while remaining:
            referred = {
                referred_name
                for name in remaining
                for referred_name in references[name]
            }
            # Nothing left refers to these. (No cycle can be made; were there
            # one all the same, its graphs end in the order they were added.)
            ending = [
                graph for name, graph in remaining.items() if name not in referred
            ] or list(remaining.values())
            for graph in ending:
                del remaining[graph.name]
                graph.finalize()

    # -- references between the graphs --------------------------------------------------

    def find_referrers(self, name: str) -> list[str]:
        """The graphs of the flow that have a node referring to graph ``name``."""
        return [
            graph.name
            for graph in self._graphs.values()
            if graph.name != name and name in graph.referenced_graph_names()
        ]

    def require_referenced_graph(self, referrer_name: str, name: str) -> TGraph:
        """The graph ``name`` for a node of graph ``referrer_name`` to refer to.

        ValueError, saying why, when the graph is not in the flow or the
        reference would make a cycle (a graph referring to itself, or to one
        that refers back to it through others). ``referrer_name`` is a name,
        not a graph: the referrer may be a new definition, built beside the
        graph the flow holds under that name.
        """
        graph = self._graphs.get(name)
        if graph is None:
            raise ValueError(
                f"Graph {name!r} is not in the flow: a graph refers only to "
                "graphs in the flow, so it is added after them"
            )
        if name == referrer_name:
            raise ValueError(f"Graph {name!r} cannot refer to itself")
        seen: set[str] = set()
        pending = [name]
        while pending:
            current = pending.pop()
            if current in seen:
                continue
            seen.add(current)
            held = self._graphs.get(current)
            if held is None:
                continue
            referred = held.referenced_graph_names()
            if referrer_name in referred:
                raise ValueError(
                    f"Graph {referrer_name!r} cannot refer to {name!r}: "
                    f"{current!r} refers to {referrer_name!r}"
                )
            pending.extend(referred)
        return graph
