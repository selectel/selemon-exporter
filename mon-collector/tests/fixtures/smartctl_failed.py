import pytest


@pytest.fixture
def expected_smartctl_failed():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# TYPE smartmon_collector_version gauge
smartmon_collector_version{version="0.0.1"} 1
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_smartctl_version gauge
smartmon_smartctl_version{version="7.4"} 1
smartmon_info{disk="/dev/sda",device_type="unknown",serial_number="",model_name=""} 1
smartmon_local_time_t{disk="/dev/sda"} 1761605272
""".strip()


@pytest.fixture
def smartctl_failed_data():
    return {
        "json_format_version": [1, 0],
        "smartctl": {
            "version": [7, 4],
            "pre_release": False,
            "svn_revision": "5530",
            "platform_info": "x86_64-linux-6.14.0-29-generic",
            "build_info": "(local build)",
            "argv": ["smartctl", "--json", "--all", "/dev/sad"],
            "messages": [
                {
                    "string": "Smartctl open device: /dev/sad failed: No such device",
                    "severity": "error",
                }
            ],
            "exit_status": 2,
        },
        "local_time": {"time_t": 1761605272, "asctime": "Tue Oct 28 01:47:52 2025 MSK"},
    }
