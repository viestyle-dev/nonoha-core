import numpy as np
import pytest

from nonoha_core.data_type import DataType, PortValueType, name_to_port_value_type
from nonoha_core.nodes.value_nodes import ZerosNode
from nonoha_core.shared_zeros import is_shared_zeros, shared_zeros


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


def test_zeros_of_any_length_look_at_the_same_row():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)

    node.inputs["dispatch"].dispatch([_times(5)])
    node.inputs["dispatch"].dispatch([_times(2400)])

    a, b = out[0][0], out[1][0]
    assert a.base is b.base  # one zero row, no memory per row or per dispatch
    assert a.strides[0] == 0 and b.strides[0] == 0
    assert is_shared_zeros(a) and is_shared_zeros(b)


def test_zeros_of_one_length_are_the_same_array_every_dispatch():
    node = ZerosNode("z")
    node.set_properties({"value_type": "f32[2]"})
    out = _capture(node)

    for _ in range(3):
        node.inputs["dispatch"].dispatch([_times(2400)])

    assert out[0][0] is out[1][0] is out[2][0]  # nothing made per dispatch


def test_zeros_cannot_be_written():
    z = shared_zeros(PortValueType(DataType.Float32, (2,)), 4)
    with pytest.raises(ValueError):
        z[0, 0] = 1.0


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
    rng = np.random.default_rng(1)
    signal = rng.standard_normal((2400, 2)).astype(np.float32)
    z = shared_zeros(PortValueType(DataType.Float32, (2,)), 2400)

    summed = np.add(signal, z)

    np.testing.assert_array_equal(summed, signal)
    assert summed.flags.writeable  # a new array, the zero row is untouched


def test_own_zeros_and_slices_are_told_apart():
    vt = PortValueType(DataType.Float32, (2,))
    assert not is_shared_zeros(np.zeros((5, 2), np.float32))  # zeros a node makes itself
    assert is_shared_zeros(shared_zeros(vt, 5)[:3])  # a slice still looks at the shared row
    assert not is_shared_zeros(shared_zeros(PortValueType(DataType.Float64, (2,)), 5).astype(np.float32))


def test_zeros_of_lengths_that_take_turns_are_all_told_as_shared():
    """Only the last view per type is kept for reuse; an earlier length's view is still shared zeros."""
    vtype = PortValueType(DataType.Float32, (3,))
    short, long_ = shared_zeros(vtype, 4), shared_zeros(vtype, 9)
    assert is_shared_zeros(short) and is_shared_zeros(long_)
    assert shared_zeros(vtype, 4) is not short  # a new view for the length that came back
    assert is_shared_zeros(short) and is_shared_zeros(shared_zeros(vtype, 4))
    assert not is_shared_zeros(np.zeros((4, 3), np.float32))
