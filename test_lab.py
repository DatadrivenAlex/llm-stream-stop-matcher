import unittest

from lab import StopMatcher

class StopTests(unittest.TestCase):
    def test_all_two_chunk_partitions(self):
        sample = 'the answer: 42</answer>drop'
        for i in range(len(sample) + 1):
            with self.subTest(split=i):
                m = StopMatcher(['</answer>', '<eos>'])
                self.assertEqual(m.feed(sample[:i]) + m.feed(sample[i:]) + m.finish(), 'the answer: 42')
                self.assertEqual(m.matched, '</answer>')

    def test_overlapping_endpoints(self):
        m = StopMatcher(['bc', 'abc'])
        self.assertEqual(m.feed('zabc!'), 'z')
        self.assertEqual(m.matched, 'abc')

    def test_unfinished_unicode_prefix(self):
        m = StopMatcher(['👋!'])
        self.assertEqual(m.feed('hi👋'), 'hi')
        self.assertEqual(m.finish(), '👋')
        self.assertEqual(m.feed('!'), '')

    def test_prefix_failure_can_start_new_match(self):
        m = StopMatcher(['aab'])
        self.assertEqual(m.feed('xaaabtail'), 'xa')

    def test_reject_empty_stop(self):
        with self.assertRaises(ValueError):
            StopMatcher([''])
