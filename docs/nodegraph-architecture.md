# NodeFlow, NodeGraph, Node, Port Architecture Relationship Diagram

## Overview

The nonoha-core visual programming system consists of four main components: **NodeFlow**, **NodeGraph**, **Node**, and **Port**.

## Architecture Diagram

```mermaid
classDiagram
    class BaseNode {
        +name: str
        +type: str
        +inputs: dict[str, StaticTypeInputPort]
        +outputs: dict[str, StaticTypeOutputPort]
        +properties: dict[str, Any]
        +parent_graph: BaseNodeGraph
        +activate()
        +finalize()
        +wait_finalized()
    }

    class BaseNodeGraph {
        +_nodes: dict[str, BaseNode]
        +_edges: dict[tuple, Edge]
        +parent_flow: BaseNodeFlow
        +add_node(node: BaseNode)
        +remove_node(node_name: str)
        +connect_nodes(...)
        +disconnect_nodes(...)
        +subscribe_graph_added(key, callback)
        +subscribe_port_added(key, callback)
        +subscribe_port_removed(key, callback)
    }

    class BaseNodeFlow {
        +graphs: dict[str, BaseNodeGraph]
        +add_graph(graph: BaseNodeGraph)
        +remove_graph(name: str)
        +get_graph(name: str)
        +find_referrers(name: str)
        +require_referenced_graph(referrer_name: str, name: str)
        +finalize()
    }

    class StaticTypePort {
        +name: str
        +direction: PortDirection
        +value_type_list: list[PortValueType]
        +callbacks: list[Callable]
        +subscribe_data_dispatch(callback)
    }

    class StaticTypeInputPort {
        +value: np.ndarray
        +dispatch_flags: list[bool]
        +receive_value(value, index)
    }

    class StaticTypeOutputPort {
        +dispatch_value(value, index)
    }

    class WholeDelivery {
        +source: StaticTypePort
        +port: StaticTypePort
        +callback()
    }

    class ValueDelivery {
        +source: StaticTypePort
        +port: StaticTypeInputPort
        +index: int
        +callback()
    }

    BaseNodeGraph --|> BaseNode : inherits
    BaseNode "1" *-- "0..*" StaticTypeInputPort : input ports
    BaseNode "1" *-- "0..*" StaticTypeOutputPort : output ports
    BaseNodeFlow "1" o-- "0..*" BaseNodeGraph : named graphs
    BaseNodeGraph "1" *-- "0..*" BaseNode : manages nodes
    BaseNodeGraph "1" *-- "0..*" WholeDelivery : delivering edges
    BaseNodeGraph "1" *-- "0..*" ValueDelivery : delivering edges
    StaticTypeInputPort --|> StaticTypePort : inherits
    StaticTypeOutputPort --|> StaticTypePort : inherits
    WholeDelivery ..> StaticTypePort : source, port
    ValueDelivery ..> StaticTypePort : source
    ValueDelivery ..> StaticTypeInputPort : port
```

`_edges` maps an edge's key `(source key, target key)` to its record,
`Edge = WholeDelivery | ValueDelivery | None`. The two record types share no
base class: `WholeDelivery` feeds a whole port (a node's input, or an output
of the graph), `ValueDelivery` feeds one value (`index`) of a node's input
port. `None` is an invalid edge (a port is not there, or the types do not
fit); the graph keeps its key and makes it deliver again when the ports
allow. Each record's `callback()` builds what the edge does with its source's
values, so connecting, reconnecting and replacing a port build it in one
place.

## Data Flow Diagram

```mermaid
flowchart LR
    subgraph NodeGraph
        direction TB
        
        subgraph GraphInputs
            GI1[Graph Input Port 1]
            GI2[Graph Input Port 2]
        end
        
        subgraph Node1
            N1I1[Input Port 1]
            N1I2[Input Port 2]
            N1P[Node Processing]
            N1O1[Output Port 1]
            
            N1I1 --> N1P
            N1I2 --> N1P
            N1P --> N1O1
        end
        
        subgraph Node2
            N2I1[Input Port 1]
            N2P[Node Processing]
            N2O1[Output Port 1]
            N2O2[Output Port 2]
            
            N2I1 --> N2P
            N2P --> N2O1
            N2P --> N2O2
        end
        
        subgraph GraphOutputs
            GO1[Graph Output Port 1]
            GO2[Graph Output Port 2]
        end
        
        GI1 -.-> N1I1
        GI2 -.-> N1I2
        N1O1 -.-> N2I1
        N2O1 -.-> GO1
        N2O2 -.-> GO2
    end
    
    style GI1 fill:#90EE90
    style GI2 fill:#90EE90
    style GO1 fill:#FFB6C1
    style GO2 fill:#FFB6C1
```

## Component Relationships

### 1. **NodeFlow**
- A named collection of graphs — the container level above the graph
- Graphs added to a flow receive a `parent_flow` back-reference (the flow-level counterpart of a node's parent-graph reference), making the flow the resolution scope for graph-to-graph references
- Holds only the in-memory collection and its lifecycle
- Knows which graph refers to which (see [References Between Graphs](#references-between-graphs))

### 2. **NodeGraph**
- Functions as a container for nodes
- Manages connections (edges) between nodes
- The graph itself behaves as a node (has input/output ports)
- Controls adding, removing, connecting, and disconnecting nodes
- Has a reference to its parent flow (when it belongs to one)

### 3. **Node**
- Basic unit of data processing
- Has input and output ports
- Maintains node-specific settings through properties
- Has a reference to its parent graph

### 4. **Port**
- Data input/output interface
- Has type information (PortValueType)
- Propagates data through callback mechanism
- Input Port: Receives data
- Output Port: Sends data

## Connection Mechanism

```python
# Node-to-node connection
graph.connect_nodes(
    output_node="Node1",
    output_port="output",
    input_node="Node2", 
    input_port="input"
)

# Graph input to node connection
graph.connect_input_to_node(
    graph_input_port="graph_input",
    node="Node1",
    node_input_port="input"
)

# Node to graph output connection
graph.connect_node_to_output(
    node="Node2",
    node_output_port="output",
    graph_output_port="graph_output"
)
```

Each kind of edge has its own function, to connect and to disconnect: it
takes the names of its own kind of ends and looks its ports up directly. An
edge from an input of the graph to an output of it is none of them. A value
is named by its number as a number is written (`in.0`, `in.12`; not `in.01`
or `in.-1`).

Two ports are joined by one edge at most. An edge from an output to the
whole of an input, and edges from that output to single values of the input
(`in.0`, `in.1`), exclude each other; so do two edges from one output to two
values of one input. The second is refused ("Port is already connected"),
and a loader keeps it as an invalid edge. To feed two values of one input
from one output, pass one of them through a node, or give the sender a
second output.

### Invalid Edges

An invalid edge is a record of an edge that does not deliver: a port it
names is not there, a value it names is not there, or the types do not fit.
It is a rescue: the wiring of a definition is kept when a plugin's ports
changed or the graph a node follows lost a port, and it delivers again when
the port is back. The definition is not rewritten for it.

An edge that is reported valid delivers: its callback is on the port its
source node has now and feeds the port its target node has now. A graph does
not hold a valid edge at a port that is not the node's.

| What happens to a port | Its edges |
| --- | --- |
| The port goes and nothing drops its edges (`remove_node_input_port` / `remove_node_output_port`; a node takes the port out of `inputs` / `outputs` itself; a load finds a port the node does not have; the graph a GraphProxy follows loses a port) | Kept as invalid edges. They deliver again when a port of that name is back and the types fit |
| The node drops them (`disconnect_all_from_node_input` / `_output`; a GraphProxy gets another `graph_name`) | Removed with the port |
| The types of a port change (`replace_node_input_port` / `replace_node_output_port`, or another port put under the same name) | The ones that fit deliver into the new port; the others stay as invalid edges |
| A node, or a port of the graph, is removed; an edge is disconnected | Removed, invalid ones too |

A node that assigns its ports itself is looked at when it reports a change
(`notify_node_updated`, `notify_properties_changed`); from then on its edges
are as in the table. Until it reports, the graph does not know: a node that
changes its ports always reports. An edge that delivers again is called
after the other edges of its source, until the graph is built again.

#### Ports That Follow a Property

A node whose ports follow a property chooses what becomes of the edges at a
port it takes away:

- Keep them: `remove_node_input_port` / `remove_node_output_port`. The edges
  stay in the definition as invalid edges (`valid` is false) and deliver
  again when `add_node_input_port` / `add_node_output_port` gives a port of
  that name whose types fit. Use this when the port may come back. An input
  also gets back its dispatch flags when it has as many values.
- Drop them: `disconnect_all_from_node_input` /
  `disconnect_all_from_node_output` before the port goes.
- Change its types: `replace_node_input_port` / `replace_node_output_port`.
  An input keeps its dispatch flags when it has as many values.

A node that assigns to `self.inputs` / `self.outputs` itself gets the first
of the three (its edges are kept) once it calls `notify_node_updated` or
`notify_properties_changed`; another port it put under a name is taken as
the third, except that the dispatch flags are the new port's own. An edge
that stays invalid for good (its port never comes back) stays in the
definition until it is disconnected.

A loader keeps an edge it cannot make with `add_invalid_edge` (and says so
in its log); the graph runs all the same. The graph remembers where such an
edge is, only on the paths where one comes about (an edge a loader cannot
make, a port that goes while its edges are kept, an input whose values
become fewer), and the ports it saw each node have last, so that removing a
node finds its edges through its ports and what the graph remembered, never
by looking at every edge.

## Data Flow Process

A value enters at an input of the graph or leaves a node's output, and is
passed on by `dispatch` along the edges, one subscriber after another. The
order, the timing and what is not covered are in
[Dispatch Order and Timing](port-system-specification.md#dispatch-order-and-timing).

## Lifecycle

A node goes through these steps, each on the event loop:

| Step | When | What a node does there |
| --- | --- | --- |
| `__init__`, `set_properties` | The graph is built | Nothing outside the node: a definition is also built only to see whether it builds, beside the graph that runs |
| `activate` | The graph is started (its graph is one of the flow's graphs by then) | Takes what it needs to run: tasks, threads, devices, connections |
| `finalize` | The node or its graph is removed | Tells what it took to stop. It does not wait for a thread, a child process, a device or the network to end |
| `wait_finalized` (async) | Awaited by who removed it, after `finalize` | Returns when what `finalize` told to stop has ended, e.g. `await asyncio.to_thread(thread.join)`. Nothing to write for a node with no such end |

Who removes a graph awaits `graph.wait_finalized()` before it starts
anything else: what a node held (a device, a file, a child process) is free
when the next one takes it, and the event loop was never blocked.

- `finalize` is also called for a node that was never activated: a
  definition built only to be checked, a graph that failed to start, the
  instance a registry makes to read a node type. Release only what this
  node took.
- A new definition is built (`__init__`, `set_properties`) while the graph
  it replaces still runs; the old nodes are finalized and waited for before
  the new ones are activated.
- Nodes are activated, and finalized, in the order of the definition, after
  every node of the graph exists.
- When `activate` raises while a graph starts, the graph does not start:
  every node of it is finalized, activated or not. When `finalize` raises,
  the other nodes are still finalized and the first error is raised
  afterwards.

## References Between Graphs

A node may refer to another graph of the same flow by name (a
`GraphProxyNode` to its target). Such a node class is also a `GraphReferrer`
and answers which graphs it refers to now (`referenced_graph_names()`); the
flow asks no other node (a graph knows them from when they are added: it
asks `isinstance(node, GraphReferrer)` once per added node). A class is a
`GraphReferrer` only by inheriting it (`class X(BaseNode, GraphReferrer)`);
`GraphReferrer.register()` is refused, and a class that leaves
`referenced_graph_names()` out is not instantiated. The
rule: **a graph runs only while the graphs it refers
to run, and those are not exchanged under it.**

| Who | Does |
| --- | --- |
| A node that takes a reference | Looks the graph up with `flow.require_referenced_graph(referrer_name, name)` when the name is applied: ValueError when the graph is not in the flow, or when the reference would make a cycle |
| `flow.add_graph(graph)` | Looks up every reference of the graph first, whatever kind of node refers (`require_referenced_graph`). Raises what that raises, or what a node raises as it is told (one that fails on a value passed to it), and does not add the graph: it is the caller's again, to be finalized |
| Who starts graphs | Starts a graph after the graphs it refers to |
| Who stops or replaces a graph | Asks `flow.find_referrers(name)` first, and leaves a graph that others refer to as it is |
| `flow.finalize()` | Ends a graph before the graphs it refers to |

### GraphProxyNode: the connection between two graphs

The proxy has the target's ports as its own ports, and values pass between
the two graphs through it. The connection is **closed** while the proxy's
graph is built and **open** while that graph is one of the flow's graphs
(`BaseNodeGraph.subscribe_graph_added`).

- Closed: an input keeps the latest value it receives, nothing passes.
- Opening passes the latest values once, the inputs first and then the
  outputs, each in the target's order (an input: the latest value it
  received; an output: what the target's output holds, its answer to those
  inputs). The proxies of one graph open in the order of its nodes. It
  opens as a whole or not at all: when a value that is passed on raises, it
  is closed again.
- Open: values pass at once, as along an edge inside a graph.

The proxy's ports follow the target's ports (`subscribe_port_added`,
`subscribe_port_removed`). What is done to the target never rewrites the
proxy's graph: an edge at a port the target no longer has stays as an
invalid edge and delivers again when a port of that name is back. Its record
keeps its place among the graph's edges; among the edges of its source port
it is then called as an edge connected at that moment, until the graph is
built from its definition again (a port calls its subscribers in the order
it holds them).

Changing the proxy's `graph_name` is a change of its own graph: the ports
the new target has too (same name, same types) stay as they are, with their
edges and dispatch flags, and the edges at ports the new target does not
have are removed. A name that arrives as a value on the proxy's
`@graph_name` port is applied the same way while the graph runs: the graph
named must be in the flow by then, and who starts graphs knows of that
reference only from then on (a definition does not show it).

A node gives and takes its ports while its graph runs (here: they follow
another graph; a node's own property is the same, see
[Ports That Follow a Property](#ports-that-follow-a-property))
with `add_node_input_port` / `remove_node_input_port` and
`add_node_output_port` / `remove_node_output_port`: a port that goes leaves
its edges as invalid edges and its dispatch flags with the graph, a port
that comes takes the dispatch flags kept for it (when it has as many values)
and makes the invalid edges at it deliver again. A loader keeps the flags a
definition stores for a port the node does not have with
`keep_missing_input_flags`; who writes the node's definition reads them
from `missing_input_flags` (written only by the graph).

## Type System

- `PortValueType`: Defines port data types and multidimensional shapes
- **Shape System**: Supports scalar, 1D, 2D, and N-dimensional arrays with type safety
  - `PortValueType(DataType.Float32)` → `"f32"` (scalar)
  - `PortValueType(DataType.Float32, (3,))` → `"f32[3]"` (1D array)
  - `PortValueType(DataType.Float32, (3, 2))` → `"f32[3x2]"` (2D matrix)
  - Variable dimensions: `(-1,)` means "any size"
- **Dispatch Flags**: Control when input ports trigger callbacks
  - `dispatch_flags: list[bool]` per input port
  - Enables selective triggering for advanced control flow
- Type compatibility is checked during connection (`port_is_connectable`)
- Values are handled as NumPy arrays
- Supports flexible connections with "Any" type

An edge is made only where the source's data type can be cast to the
target's without loss (as numpy's `can_cast(..., casting="safe")`: f32 into
f64, not f64 into f32). An edge that narrows is refused ("Port is not
connectable"), and a loader keeps it as an invalid edge. To narrow on
purpose, put an `AsType` node between the two ports.

> **📚 For detailed specification**: See [Port System Specification](port-system-specification.md)

## What a Node Reads of Its Graph

### Data Folder

A node reads and writes its graph's files under
`self.parent_graph.persist.data_dir_path` (a `Path`; for a graph stored as a
folder, `<graph>.vng/data`). Every kind of persist has it. Use it from
`activate` on: `__init__` has no parent graph. `persist` is `None` for a
graph that is not stored, and the folder may not exist yet: create it before
writing. A host may serve the same folder to its clients.

### Hidden Mark

`graph.hidden` says whether the graph is marked hidden: who holds the graph
(a host) shows what is inside it only to the clients it trusts fully. A node
that gives out what the graph holds reads it instead of the definition.
`graph.subscribe_hidden_changed(key, callback)` calls `callback(hidden)`
when the mark changes while the graph runs (`unsubscribe_hidden_changed(key)`
ends it); the callback must not raise. A graph that is not stored is not
hidden. The callbacks are called in the same step as the mark changes,
before the request that changed it is answered: no client is served between
the two.

## Persistence

- `NodeGraphPersist` interface abstracts persistence
- `FileNodeGraphPersist` implements file save/load functionality
- Saves nodes, edges, properties, and port configurations

This architecture enables a flexible and type-safe visual programming system.
