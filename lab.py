class StopMatcher:
    def __init__(self, stops):
        stops = tuple(stops)
        if not stops or any(not isinstance(s, str) or not s for s in stops):
            raise ValueError('provide one or more nonempty string stops')
        self._stops = tuple(sorted(set(stops), key=lambda s: (-len(s), s)))
        self._prefixes = {s[:i] for s in stops for i in range(1, len(s))}
        self._pending = ''
        self._closed = False
        self.matched = None

    def feed(self, text):
        if not isinstance(text, str):
            raise TypeError('expected decoded text')
        if self._closed:
            return ''
        out = []
        for char in text:
            self._pending += char
            marker = next((s for s in self._stops if self._pending.endswith(s)), None)
            if marker is not None:
                out.append(self._pending[:-len(marker)])
                self.matched = marker
                self._pending = ''
                self._closed = True
                break
            while self._pending and self._pending not in self._prefixes:
                out.append(self._pending[0])
                self._pending = self._pending[1:]
        return ''.join(out)

    def finish(self):
        self._closed = True
        out, self._pending = self._pending, ''
        return out
