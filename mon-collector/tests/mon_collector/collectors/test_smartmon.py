import json
from unittest.mock import Mock

import pytest

from mon_collector.collectors.smartmon import SmartmonCollector
from mon_collector.utils.base import UtilException


@pytest.mark.parametrize(
    "disk, smartctl_fixture, expected",
    [
        ("sda", "smartctl_exception_data", "expected_smartctl_exception"),
        ("sda", "smartctl_failed_data", "expected_smartctl_failed"),
        ("nvme0n1", "smartctl_nvme_data", "expected_smartctl_nvme"),
        ("nvme0n1", "smartctl_nvme_data2", "expected_smartctl_nvme2"),
        ("sda", "smartctl_ssd_data", "expected_smartctl_ssd"),
        ("sda", "smartctl_ssd_data2", "expected_smartctl_ssd2"),
        ("sda", "smartctl_hdd_data", "expected_smartctl_hdd"),
        ("sda", "smartctl_hdd_data2", "expected_smartctl_hdd2"),
    ],
)
def test_smartmon(monkeypatch, request, disk, smartctl_fixture, expected):
    monkeypatch.setattr("mon_collector.collectors.smartmon.COLLECTOR_VERSION", "0.0.1")
    collector = SmartmonCollector()
    monkeypatch.setattr(collector, "list_block_devices", lambda: [disk])

    smartctl_input = request.getfixturevalue(smartctl_fixture)

    if isinstance(smartctl_input, Exception):
        monkeypatch.setattr(
            collector.smartctl_util, "run_smartctl", Mock(side_effect=smartctl_input)
        )
    else:
        monkeypatch.setattr(
            collector.smartctl_util, "run_smartctl", Mock(return_value=smartctl_input)
        )

    result = collector.collect_metrics()

    expected_metrics = request.getfixturevalue(expected)

    result_lines = set(result.strip().splitlines())
    expected_lines = set(expected_metrics.strip().splitlines())

    assert result_lines == expected_lines


def test_smartmon_exit_code_4(monkeypatch, request):
    monkeypatch.setattr("mon_collector.collectors.smartmon.COLLECTOR_VERSION", "0.0.1")
    collector = SmartmonCollector()
    disk = "nvme0n1"
    monkeypatch.setattr(collector, "list_block_devices", lambda: [disk])

    nvme_data = request.getfixturevalue("smartctl_nvme_data")

    def mock_run_smartctl(dev):
        raise UtilException("mocked error")

    collector.smartctl_util.run_smartctl = mock_run_smartctl

    monkeypatch.setattr(
        collector.smartctl_util.__class__, "last_exit_code", property(lambda self: 4)
    )
    monkeypatch.setattr(
        collector.smartctl_util.__class__,
        "last_out",
        property(lambda self: json.dumps(nvme_data)),
    )

    result = collector.collect_metrics()
    expected_metrics = request.getfixturevalue("expected_smartctl_nvme")
    result_lines = set(result.strip().splitlines())
    expected_lines = set(expected_metrics.strip().splitlines())

    assert result_lines == expected_lines


def test_smartmon_exit_code_12(monkeypatch, request):
    monkeypatch.setattr("mon_collector.collectors.smartmon.COLLECTOR_VERSION", "0.0.1")
    collector = SmartmonCollector()
    disk = "nvme0n1"
    monkeypatch.setattr(collector, "list_block_devices", lambda: [disk])

    nvme_data = request.getfixturevalue("smartctl_nvme_scsi_data")

    def mock_run_smartctl(dev):
        raise UtilException("mocked error")

    collector.smartctl_util.run_smartctl = mock_run_smartctl

    monkeypatch.setattr(
        collector.smartctl_util.__class__, "last_exit_code", property(lambda self: 12)
    )
    monkeypatch.setattr(
        collector.smartctl_util.__class__,
        "last_out",
        property(lambda self: json.dumps(nvme_data)),
    )

    result = collector.collect_metrics()
    expected_metrics = request.getfixturevalue("expected_smartctl_nvme_scsi")
    result_lines = set(result.strip().splitlines())
    expected_lines = set(expected_metrics.strip().splitlines())

    assert result_lines == expected_lines
