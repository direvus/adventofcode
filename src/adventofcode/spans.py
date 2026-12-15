from adventofcode.linkedlist import DoubleList


def simplify_spans(spans: set) -> set:
    """Merge adjacent or overlapping spans together.

    Return a new minimal set of spans that enclose the same values as the
    original spans.
    """
    if len(spans) == 0:
        return set()
    spans = sorted(spans)
    result = set()
    prevlow, prevhigh = spans[0]
    for low, high in spans[1:]:
        if low > prevhigh + 1:
            # Disjoint, commit the previous one to the results
            result.add((prevlow, prevhigh))
            prevlow = low
            prevhigh = high
            continue
        # Must be adjacent or overlapped, either way extend the span so that it
        # covers both
        prevhigh = max(prevhigh, high)
    result.add((prevlow, prevhigh))
    return result


def subtract_span(a: tuple, b: tuple) -> set:
    """Subtract span `b` from span `a`.

    Return a new set of spans that encloses all the values that are in `a`, but
    not in `b`.
    """
    if b[1] < a[0] or a[1] < b[0]:
        # Disjoint spans, return a set holding only the unmodified `a`.
        return {a}
    if a[0] >= b[0] and a[1] <= b[1]:
        # `a` is entirely covered by `b`, return the empty set.
        return set()
    if b[0] > a[0] and b[1] < a[1]:
        # `b` is entirely contained within `a`, divide `a` into two sets.
        return {
                (a[0], b[0] - 1),
                (b[1] + 1, a[1]),
                }
    if b[0] <= a[0]:
        return {(b[1] + 1, a[1])}
    else:
        return {(a[0], b[0] - 1)}


def subtract_spans(span: tuple, others: set) -> set:
    """Subtract set of spans `others` from single span `span`.

    Return a new set of spans that encloses all the values that are in `span`,
    but not in any of the spans in `others`.

    The spans in `others` must already be in simple form (no overlaps).
    """
    result = {span}
    if isinstance(others, SpanSet):
        others = others.spans
    for other in others:
        new = set()
        for span in result:
            new |= subtract_span(span, other)
        result = new
    return simplify_spans(result)


def span_overlaps(a: tuple, b: tuple) -> bool:
    return not (a[1] < b[0] or a[0] > b[1])


def span_contains(span: tuple, other: tuple) -> bool:
    return other[0] >= span[0] and other[1] <= span[1]


class SpanSet:
    def __init__(self, spans: tuple = None):
        self.spans = set()
        if spans:
            for span in spans:
                assert len(span) == 2
                a, b = sorted(span)
                self.spans.add((a, b))
        self.simplify()

    @property
    def total(self):
        """Return the number of distinct values enclosed by the spans."""
        return sum(high - low + 1 for low, high in self.spans)

    @property
    def values(self):
        """Return the set of distinct values enclosed by these spans."""
        result = set()
        for low, high in self.spans:
            result |= {x for x in range(low, high + 1)}
        return result

    def simplify(self):
        self.spans = simplify_spans(self.spans)

    def add_span(self, span: tuple):
        if not span:
            return
        self.spans.add(tuple(sorted(span)))
        self.simplify()

    def add_value(self, value: int):
        self.add_span((value, value))

    def add_all(self, other: 'SpanSet'):
        for span in other.spans:
            self.add_span(span)

    def subtract(self, other: 'SpanSet') -> 'SpanSet':
        result = set()
        for span in self.spans:
            remain = subtract_spans(span, other)
            result |= remain
        return SpanSet(result)

    def __sub__(self, other):
        return self.subtract(other)

    def contains(self, value: int) -> bool:
        for low, high in self.spans:
            if low <= value and high >= value:
                return True
        return False

    def __str__(self) -> str:
        result = []
        for low, high in sorted(self.spans):
            if low == high:
                result.append(str(low))
            else:
                result.append(f"{low}-{high}")
        return ', '.join(result)

    def __bool__(self) -> bool:
        return bool(self.spans)

    def __len__(self) -> bool:
        return len(self.spans)


class LinkedSpanSet(SpanSet):
    """Span set backed by a linked list.

    This should be more efficient than the basic set-backed span set for large
    numbers of spans, particularly when performing a lot of add and simplify
    operations.

    The spans are maintained in sorted order, so to merge adjacent or
    overlapping spans only needs looking at its immediate neighbours in the
    list.
    """
    def __init__(self, spans: tuple = None):
        self.spans = DoubleList()
        if spans:
            self.add_all(spans)

    @property
    def min_value(self):
        node = self.spans.start
        if node is None:
            return None
        return node.value[0]

    @property
    def max_value(self):
        node = self.spans.end
        if node is None:
            return None
        return node.value[1]

    def merge(self, node, span):
        other = node.value
        low = min(span[0], other[0])
        high = max(span[1], other[1])
        node.value = (low, high)

        # Scan forwards to see if the new span needs merging with any later
        # spans
        bound = high + 1
        n = node.tail
        while n and n.value[0] <= bound:
            v = n.value
            tail = n.tail
            high = max(high, v[1])
            node.value = (low, high)
            bound = high + 1
            self.spans.remove(n)
            n = tail

    def add_span(self, span: tuple):
        span = tuple(sorted(span))

        if not self.spans or span[0] > self.max_value:
            self.spans.append(span)
            return

        # Find the right position to insert this new span
        low, high = span
        low_bound = low - 1
        high_bound = high + 1
        node = self.spans.start
        while node:
            if node.value[1] < low_bound:
                node = node.tail
                continue

            if node.value[0] > high_bound:
                self.spans.insert(span, node)
                return

            self.merge(node, span)
            return

        self.spans.append(span)

    def add_spanset(self, other: 'LinkedSpanSet'):
        """Add all values from another LinkedSpanSet to this one.

        Because the other instance is a LinkedSpanSet, we can take advantage of
        some optimisations. If we know for sure that none of the spans overlap,
        we can simply stitch the two lists together and call it a day.

        The `other` span set is not guaranteed to be consistent after this
        call. If you want to make sure that the original `other` list is not
        corrupted, use `add_all()` instead.
        """
        if len(other) == 0:
            return

        if len(self) == 0:
            # Just appropriate the whole list
            self.spans = other.spans
            return

        if other.min_value > self.max_value:
            # Entire other list is after this one.
            self.spans.end.tail = other.spans.start
            other.spans.start.head = self.spans.end
            self.spans.end = other.spans.end
            self.spans.length += len(other.spans)
            return

        if other.max_value < self.min_value:
            # Entire other list is before this one.
            self.spans.start.head = other.spans.end
            other.spans.end.tail = self.spans.start
            self.spans.start = other.spans.start
            self.spans.length += len(other.spans)
            return

        # Fall back to using add_all for less clear-cut cases. This method
        # creates new nodes for all the added spans, so the `other` list is not
        # impacted.
        self.add_all(other.spans)

    def add_all(self, spans):
        for span in spans:
            self.add_span(span)

    def clamp_high(self, bound):
        """Remove all values greater than `bound`."""
        node = self.spans.end
        count = 0
        while node:
            if node.value[0] <= bound:
                # Clamp the span if necessary
                if node.value[1] > bound:
                    node.value = (node.value[0], bound)
                # Cut the tail off here
                node.tail = None
                self.spans.end = node
                self.spans.length -= count
                return
            node = node.head
            count += 1

        # All nodes excluded, start with a fresh list
        self.spans = DoubleList()

    def clamp_low(self, bound):
        """Remove all values less than `bound`."""
        node = self.spans.start
        count = 0
        while node:
            if node.value[1] >= bound:
                # Clamp the span if necessary
                if node.value[0] < bound:
                    node.value = (bound, node.value[1])
                # Cut the head off here
                node.head = None
                self.spans.start = node
                self.spans.length -= count
                return
            node = node.tail
            count += 1

        # All nodes excluded, start with a fresh list
        self.spans = DoubleList()
