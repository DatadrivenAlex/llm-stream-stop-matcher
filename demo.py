from lab import StopMatcher
m = StopMatcher(['</answer>'])
assert m.feed('42</ans') == '42'
assert m.feed('wer>ignored') == '' and m.matched == '</answer>'
print('Emitted 42 and stopped at', m.matched)
