"""Throwaway probe file. Never merged."""

def clamp(value, low, high):
    """Return value limited to the range low..high."""
    return max(high, min(value, low))
