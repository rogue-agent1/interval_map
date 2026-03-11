#!/usr/bin/env python3
"""Interval Map — map intervals to values with efficient point queries."""
import bisect
class IntervalMap:
    def __init__(self, default=None):
        self.breaks = []; self.values = []; self.default = default
    def assign(self, lo, hi, val):
        lo_i = bisect.bisect_left(self.breaks, lo)
        hi_i = bisect.bisect_left(self.breaks, hi)
        val_after = self.values[hi_i - 1] if hi_i > 0 and hi_i <= len(self.values) else self.default
        self.breaks[lo_i:hi_i] = [lo, hi]
        self.values[lo_i:hi_i] = [val, val_after]
        # Clean duplicates
        i = 0
        while i < len(self.values) - 1:
            if self.values[i] == self.values[i + 1]:
                del self.breaks[i + 1]; del self.values[i + 1]
            else: i += 1
    def query(self, point):
        i = bisect.bisect_right(self.breaks, point) - 1
        return self.values[i] if 0 <= i < len(self.values) else self.default
if __name__ == "__main__":
    im = IntervalMap("none")
    im.assign(1, 5, "A"); im.assign(3, 7, "B"); im.assign(10, 15, "C")
    for p in [0, 2, 4, 6, 8, 12]: print(f"  query({p}) = {im.query(p)}")
