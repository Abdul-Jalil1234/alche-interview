# Rain

Calculate how many square units of water are retained between walls of unit
width after it rains.

## Task 0. Rain

File: `0-rain.py`

Prototype: `def rain(walls)`

- `walls` is a list of non-negative integers.
- Returns an integer: the total amount of rainwater retained.
- The ends of the list are not walls, so they do not retain water.
- An empty list returns `0`.

## Approach

Two pointers move inward from both ends, tracking the highest wall seen on
each side. The side with the lower maximum is processed first, since that
maximum sets the water level there.

Time complexity: O(n). Space complexity: O(1).

## Usage

```python
rain = __import__('0-rain').rain
print(rain([0, 1, 0, 2, 0, 3, 0, 4]))  # 6
```
