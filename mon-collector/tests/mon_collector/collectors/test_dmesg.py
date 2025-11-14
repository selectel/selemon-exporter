from unittest.mock import Mock

import pytest

from mon_collector.collectors.dmesg import DmesgCollector


@pytest.mark.parametrize(
    "dmesg_fixture, expected_counts",
    [
        ("dmesg_logs_gpu", {"mce": 0, "gpu": 28, "io": 0, "fail": 11, "blk": 0}),
        ("dmesg_logs_mce", {"mce": 3, "gpu": 0, "io": 0, "fail": 0, "blk": 0}),
        ("dmesg_logs_no_mce", {"mce": 0, "gpu": 0, "io": 0, "fail": 0, "blk": 0}),
        ("dmesg_logs_blk", {"mce": 0, "gpu": 0, "io": 23, "fail": 12, "blk": 23}),
        ("dmesg_logs_empty", {"mce": 0, "gpu": 0, "io": 0, "fail": 0, "blk": 0}),
        ("dmesg_logs_exception", None),
    ],
)
def test_dmesg(monkeypatch, request, expected_metrics, dmesg_fixture, expected_counts):
    collector = DmesgCollector()
    dmesg_input = request.getfixturevalue(dmesg_fixture)

    if isinstance(dmesg_input, Exception):
        collector.dmesg_util.read_dmesg = Mock(side_effect=dmesg_input)
    else:
        collector.dmesg_util.read_dmesg = Mock(return_value=dmesg_input)

    result = collector.collect_metrics()

    if expected_counts is None:
        assert result == ""
    else:
        expected_lines = expected_metrics(expected_counts)
        for line in expected_lines:
            assert line in result
