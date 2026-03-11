#!/usr/bin/env python3
"""Strand sort — extract sorted sublists and merge."""
import sys, random
def strand_sort(arr):
    arr = list(arr); result = []; strands = 0
    while arr:
        sub = [arr.pop(0)]; i = 0; strands += 1
        while i < len(arr):
            if arr[i] >= sub[-1]: sub.append(arr.pop(i))
            else: i += 1
        merged = []; ri = si = 0
        while ri < len(result) and si < len(sub):
            if result[ri] <= sub[si]: merged.append(result[ri]); ri += 1
            else: merged.append(sub[si]); si += 1
        merged.extend(result[ri:]); merged.extend(sub[si:]); result = merged
    return result, strands
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*5), n)
    result, s = strand_sort(arr)
    print(f"Sorted {n} items in {s} strands: {result[:15]}")
