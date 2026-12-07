# `utils.py`

Small helper functions used by `agent_sdk`.

```python
from agent_sdk.utils import calculate_average, get_user_name
```

## Functions

### `calculate_average(numbers)`

Returns the arithmetic mean of a sequence of numbers.

| Parameter | Type | Description |
|-----------|------|-------------|
| `numbers` | sized iterable of numbers (e.g. `list`, `tuple`) | The values to average. |

**Returns:** `float`. The mean of `numbers`, or `0.0` if `numbers` is empty or `None`.

**Notes:**
- `numbers` must support `len()`. Generators and other one-pass iterators are not supported and raise `TypeError`.
- Non-numeric elements raise `TypeError`.

**Examples:**

```python
calculate_average([1, 2, 3, 4])   # 2.5
calculate_average((10, 20))       # 15.0
calculate_average([])             # 0.0
calculate_average(None)           # 0.0
```

---

### `get_user_name(user)`

Returns a user's name in uppercase.

| Parameter | Type | Description |
|-----------|------|-------------|
| `user` | `dict` (or any object with a `.get()` method) | A user record that may contain a `"name"` key. |

**Returns:** `str`. `user["name"]` in uppercase, or `""` when:
- `user` is empty or `None`
- the `"name"` key is missing
- the `"name"` value is not a string

**Notes:**
- A non-empty `user` must have a `.get()` method. Other objects raise `AttributeError`.

**Examples:**

```python
get_user_name({"name": "Ada"})     # "ADA"
get_user_name({"name": None})      # ""
get_user_name({"id": 42})          # ""
get_user_name({})                  # ""
get_user_name(None)                # ""
```
