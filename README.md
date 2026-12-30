# Streaming text stop matcher

Apply exact stop sequences to streamed model text without emitting a partial stop marker.

This is a small educational Python lab using synthetic examples. It does not call a live model or an external service and is not a production integration.

## Quick example

```python
from lab import StopMatcher
m = StopMatcher(['</answer>'])
assert m.feed('42</ans') == '42'
assert m.feed('wer>ignored') == '' and m.matched == '</answer>'
print('Emitted 42 and stopped at', m.matched)
```

## Design and scope

Input chunks are decoded Python strings, not raw bytes. Matching is case-sensitive and uses Unicode code points without normalization. The matcher retains any suffix that might become a full stop. It stops at the first completed marker in stream order; if two markers finish on the same character, the earliest-starting (longer) one wins. Call `finish()` at end of stream to emit any unmatched suffix.

## Run the tests

No third-party Python dependencies. From the repository root:

```sh
python -m unittest discover -v
python demo.py
```
