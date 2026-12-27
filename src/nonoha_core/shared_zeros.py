"""Shared zeros: a value of zeros that costs no memory per dispatch.

``shared_zeros(value_type, count)`` is ``np.zeros((count, *shape))`` as a
read-only broadcast view of one zero row (stride 0 along the batch): the row
is made once per type and shape, so any count costs the same and nothing is
allocated per dispatch. ``is_shared_zeros(value)`` tells such a value from
others in O(1), so a node summing its inputs can skip it.

Like every dispatched value, it is read-only for the receiver; zeros a node
makes on its own (``np.zeros``) are not shared zeros.
"""

from __future__ import annotations

import numpy as np

from nonoha_core.data_type import (
    NUMBER_DATA_TYPES,
    DataType,
    PortValueType,
    data_type_to_numpy_dtype,
)

# (dtype, shape of one row) -> the read-only zero row the views look at. Rows
# are never dropped, so their ids stay theirs: _ROW_IDS tells a row by identity.
_ROWS: dict[tuple[np.dtype, tuple[int, ...]], np.ndarray] = {}
_ROW_IDS: set[int] = set()
# The type's name (its data type and the shape of one row, e.g. "f32[2]") ->
# the view made last: a sender of one length every dispatch (an audio block)
# gets the same array, nothing made per dispatch. Looked up before anything
# else, by the name (a str keeps its hash), so the call of every block costs
# one lookup.
_LAST_VIEWS: dict[str, np.ndarray] = {}
# ids of the views in _LAST_VIEWS (alive while there, so their ids stay theirs):
# the value of every block is told by its own id, before looking at its base
_LAST_VIEW_IDS: set[int] = set()


def shared_zeros(value_type: PortValueType, count: int) -> np.ndarray:
    """Zeros of shape ``(count, *value_type.shape)``: a read-only view of one shared row."""
    view = _LAST_VIEWS.get(value_type.name)
    if view is not None and len(view) == count:
        return view
    dtype = data_type_to_numpy_dtype(value_type.data_type)
    if dtype is None or not (
        value_type.data_type in NUMBER_DATA_TYPES or value_type.data_type == DataType.Bool
    ):
        raise ValueError(f"Zeros are defined for numbers and bool, not {value_type.name}")
    if any(d < 0 for d in value_type.shape):
        raise ValueError(f"Zeros need a fixed shape: {value_type.name}")
    key = (dtype, value_type.shape)
    row = _ROWS.get(key)
    if row is None:
        row = np.zeros(value_type.shape, dtype=dtype)
        row.setflags(write=False)
        _ROWS[key] = row
        _ROW_IDS.add(id(row))
    view = np.broadcast_to(row, (count, *value_type.shape))
    replaced = _LAST_VIEWS.get(value_type.name)
    if replaced is not None:
        _LAST_VIEW_IDS.discard(id(replaced))
    _LAST_VIEWS[value_type.name] = view
    _LAST_VIEW_IDS.add(id(view))
    return view


def is_shared_zeros(value: np.ndarray) -> bool:
    """Whether ``value`` is a view of a shared zero row (made by ``shared_zeros``)."""
    return id(value) in _LAST_VIEW_IDS or id(value.base) in _ROW_IDS
