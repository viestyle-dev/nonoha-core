import numpy as np
import pytest

from nonoha_core.data_type import name_to_port_value_type
from nonoha_core.node import BaseNode, BaseNodeGraph
from nonoha_core.nodes.value_nodes import ZerosNode
from nonoha_core.port import StaticTypeInputPort


def _capture(node: ZerosNode) -> list[list[np.ndarray]]:
    captured: list[list[np.ndarray]] = []
    node.outputs["zeros"].subscribe(id(captured), lambda values: captured.append(values))
    return captured


def _times(n: int) -> np.ndarray:
    return np.arange(n, dtype=np.float64)


def test_zeros_rows_follow_the_dispatch_length_and_the_type():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(5)])

    z = out[0][0]
    assert z.shape == (5, 2) and z.dtype == np.float32
    assert not z.any()


def test_zeros_scalar_type_gives_one_value_per_row():
    node = ZerosNode("z")
    node.set_properties({"value_type": "i32"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([np.zeros((3, 4), np.uint8)])  # any type, its batch counts

    assert out[0][0].shape == (3,) and out[0][0].dtype == np.int32


def test_zeros_sends_nothing_for_an_empty_dispatch():
    node = ZerosNode("z")
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(0)])

    assert out == []


def test_zeros_of_one_length_are_the_same_array_every_dispatch():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)

    for _ in range(3):
        node.inputs["dispatch"].dispatch([_times(2400)])

    assert out[0][0] is out[1][0] is out[2][0]  # nothing made per dispatch


def test_zeros_follow_a_new_length():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(5)])
    node.inputs["dispatch"].dispatch([_times(9)])
    node.inputs["dispatch"].dispatch([_times(9)])

    assert [z.shape for (z,) in out] == [(5, 2), (9, 2), (9, 2)]
    assert out[1][0] is out[2][0]


def test_zeros_cannot_be_written():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)
    node.inputs["dispatch"].dispatch([_times(4)])

    with pytest.raises(ValueError):
        out[0][0][0, 0] = 1.0


def test_zeros_type_change_replaces_the_port():
    node = ZerosNode("z")
    before = node.outputs["zeros"]

    node.set_properties({"value_type": "f64[3]"})

    after = node.outputs["zeros"]
    assert after is not before
    assert after.value_type_list == [name_to_port_value_type("f64[3]")]
    assert node.properties["value_type"] == "f64[3]"


def test_zeros_refuses_types_without_zeros():
    node = ZerosNode("z")
    with pytest.raises(ValueError):
        node.set_properties({"value_type": "str"})
    with pytest.raises(ValueError):
        node.set_properties({"value_type": "f32[?]"})
    assert node.properties["value_type"] == "f32"


def test_adding_zeros_to_a_signal_keeps_its_values():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)
    node.inputs["dispatch"].dispatch([_times(2400)])
    rng = np.random.default_rng(1)
    signal = rng.standard_normal((2400, 2)).astype(np.float32)

    summed = np.add(signal, out[0][0])

    np.testing.assert_array_equal(summed, signal)
    assert summed.flags.writeable  # a new array; the node's zeros are untouched


def test_a_type_change_sends_zeros_of_the_new_type():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    node.inputs["dispatch"].dispatch([_times(3)])
    node.set_properties({"value_type": "f64[3]"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(3)])

    assert out[0][0].shape == (3, 3) and out[0][0].dtype == np.float64


def test_zeros_of_bool_are_false():
    node = ZerosNode("z")
    node.set_properties({"value_type": "bool[3]"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(2)])

    z = out[0][0]
    assert z.shape == (2, 3) and z.dtype == np.bool_ and not z.any()


def test_zeros_hold_one_row_whatever_the_number_of_rows():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(2400)])
    node.inputs["dispatch"].dispatch([_times(7)])

    for (z,) in out:
        assert z.strides[0] == 0  # every row is the same row
        assert np.shares_memory(z, out[0][0])  # one zero row for every length
    assert out[0][0].base is not None and out[0][0].base.nbytes <= 2 * 4


def test_a_scalar_type_holds_one_value_whatever_the_number_of_rows():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f64"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(1000)])

    z = out[0][0]
    assert z.shape == (1000,) and z.strides == (0,) and not z.any()


# --- dispatch_on_init: one zero row at activation, like the other Value nodes ---


def test_zeros_send_one_row_at_activation():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})

    node._do_activate()

    values = node.outputs["zeros"].current_values
    assert values is not None
    z = values[0]
    assert z.shape == (1, 2) and z.dtype == np.float32 and not z.any()
    assert not z.flags.writeable


class _Sink(BaseNode):
    def __init__(self, name: str):
        super().__init__(name, "Sink")
        self.received: list[list[np.ndarray]] = []
        port = StaticTypeInputPort("in", [name_to_port_value_type("f32[2]")])
        port.subscribe(id(self), self.received.append)
        self.inputs[port.name] = port


def test_a_port_connected_to_zeros_gets_the_row_at_once():
    graph = BaseNodeGraph("g", {})
    zeros = ZerosNode("z")
    zeros.set_properties({"value_type": "f32[2]"})
    sink = _Sink("snk")
    graph.add_node(zeros)
    graph.add_node(sink)
    zeros._do_activate()

    graph.connect_nodes("z", "zeros", "snk", "in")

    assert len(sink.received) == 1
    assert sink.received[0][0].shape == (1, 2)


def test_zeros_send_the_new_row_when_the_type_changes():
    node = ZerosNode("z")
    node._do_activate()

    node.set_properties({"value_type": "f64[3]"})

    values = node.outputs["zeros"].current_values
    assert values is not None
    assert values[0].shape == (1, 3) and values[0].dtype == np.float64


def test_zeros_send_nothing_at_activation_when_dispatch_on_init_is_false():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]", "dispatch_on_init": False})
    out = _capture(node)

    node._do_activate()
    node.set_properties({"value_type": "f64[3]"})

    assert out == []
    assert node.properties["dispatch_on_init"] is False


def test_zeros_follow_the_dispatch_rows_after_the_initial_row():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)
    node._do_activate()

    node.inputs["dispatch"].dispatch([_times(2400)])

    assert [z.shape for (z,) in out] == [(1, 2), (2400, 2)]
    assert np.shares_memory(out[0][0], out[1][0])  # the same zero row
