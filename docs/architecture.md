# Architecture

The CLI reads a local JSON document, validates its shape, calls pure analysis functions, normalizes findings, and renders text or JSON. The analysis layer has no network client and no remediation path. Synthetic tests exercise the behavior without production systems.
