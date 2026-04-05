"""Helpers for parsing /download_list command arguments."""

from typing import List, Tuple


def parse_download_list_ranges(ranges_str: str) -> List[Tuple[int, int]]:
    """Parse comma-separated message IDs and ranges.

    Examples
    --------
    1359,1354,1221 -> [(1359, 1359), (1354, 1354), (1221, 1221)]
    100-105,120 -> [(100, 105), (120, 120)]
    """

    result: List[Tuple[int, int]] = []
    for token in ranges_str.split(","):
        token = token.strip()
        if not token:
            raise ValueError("empty token")

        if "-" in token:
            parts = token.split("-", maxsplit=1)
            if len(parts) != 2:
                raise ValueError(f"invalid range token: {token}")
            start = int(parts[0].strip())
            end = int(parts[1].strip())
            if end < start:
                raise ValueError(f"end_offset_id < start_offset_id, {end} < {start}")
            result.append((start, end))
        else:
            value = int(token)
            result.append((value, value))

    if not result:
        raise ValueError("empty ranges")

    return result
