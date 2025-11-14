import pytest

from mon_collector.utils.base import UtilException


@pytest.fixture
def expected_smartctl_exception():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# TYPE smartmon_collector_version gauge
smartmon_collector_version{version="0.0.1"} 1
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_smartctl_version gauge
smartmon_smartctl_version{version="unknown"} 1
""".strip()


@pytest.fixture
def smartctl_exception_data():
    return UtilException("smartctl failed")
