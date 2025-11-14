import pytest


@pytest.fixture
def expected_smartctl_nvme_scsi():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# TYPE smartmon_collector_version gauge
smartmon_collector_version{version="0.0.1"} 1
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_smartctl_version gauge
smartmon_smartctl_version{version="unknown"} 1
smartmon_info{disk="/dev/nvme0n1",device_type="unknown",serial_number="",model_name=""} 1
""".strip()


@pytest.fixture
def smartctl_nvme_scsi_data():
    return {}
