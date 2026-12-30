"""Ordering of relative dates in timeline specifications."""

import sys
from argparse import ArgumentParser

import pytest


@pytest.fixture(scope="module")
def timeline_api():
    # The core configuration parser does not depend on the plotting stack.
    if sys.version_info < (3, 10):
        pytest.skip("timeline uses Python 3.10 type annotations")
    pytest.importorskip("numpy")
    pytest.importorskip("matplotlib")
    pytest.importorskip("yaml")
    from epochs import timeline

    return timeline


@pytest.mark.parametrize("reverse", [False, True])
def test_branched_timeline(timeline_api, reverse):
    timeline = timeline_api.loads("""
Plan: {type: timeline, start: "2026-01-01", end: "2026-01-31"}
Planning: {type: interval, start: "2026-01-01", end: "2026-01-02"}
Design: {type: interval, start_after: Planning, duration: 2 days}
Review: {type: line, start_after: Design}
Docs: {type: band, start_after: Design, duration: 1 week}
Build: {type: interval, start_after: Design, duration: 3 days}
QA: {type: interval, start_after: Build, duration: 2 days}
Ship: {type: event, start_after: QA}
""")
    if reverse:
        timeline = dict(reversed(list(timeline.items())))

    timeline_api.order_timeline(timeline, ArgumentParser(), verbose=False)

    assert timeline["Design"]["start"] == "2026-01-02"
    assert timeline["Design"]["end"] == "2026-01-04"
    assert timeline["Review"]["date"] == "2026-01-04"
    assert timeline["Docs"]["start"] == "2026-01-04"
    assert timeline["Docs"]["end"] == "2026-01-11"
    assert timeline["Build"]["start"] == "2026-01-04"
    assert timeline["Build"]["end"] == "2026-01-07"
    assert timeline["QA"]["start"] == "2026-01-07"
    assert timeline["QA"]["end"] == "2026-01-09"
    assert timeline["Ship"]["date"] == "2026-01-09"


def test_circular_timeline(timeline_api):
    timeline = timeline_api.loads("""
Plan: {type: timeline, start: "2026-01-01", end: "2026-01-31"}
Other: {type: event, start_after: Plan}
First: {type: interval, start_after: 2, duration: 1 day}
2: {type: band, start_after: First, duration: 2 days}
""")
    with pytest.raises(timeline_api.ParsingError, match="First, 2"):
        timeline_api.order_timeline(timeline, ArgumentParser(), verbose=False)
