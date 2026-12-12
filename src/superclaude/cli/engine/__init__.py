"""The sweep engine: shared run frequency, overlap lock, state and health helpers (issue 1210).

Stage 1 holds only the helpers that the sweep and the ask net both use. This package imports
nothing from ``superclaude.cli.sweep`` or ``superclaude.cli.asks``.
"""
