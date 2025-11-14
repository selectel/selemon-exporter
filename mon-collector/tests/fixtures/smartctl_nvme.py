import pytest


@pytest.fixture
def expected_smartctl_nvme():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# TYPE smartmon_collector_version gauge
smartmon_collector_version{version="0.0.1"} 1
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_smartctl_version gauge
smartmon_smartctl_version{version="7.4"} 1
smartmon_info{disk="/dev/nvme0n1",device_type="nvme",serial_number="20412CBC17C8",model_name="Micron_7300_MTFDHBE960TDF"} 1
smartmon_local_time_t{disk="/dev/nvme0n1"} 1761601129
smartmon_logical_block_size_bytes{disk="/dev/nvme0n1"} 512
smartmon_nvme_available_spare_threshold{disk="/dev/nvme0n1"} 5
smartmon_nvme_available_spare{disk="/dev/nvme0n1"} 100
smartmon_nvme_controller_busy_time{disk="/dev/nvme0n1"} 1089118
smartmon_nvme_critical_comp_time{disk="/dev/nvme0n1"} 0
smartmon_nvme_critical_warning{disk="/dev/nvme0n1"} 0
smartmon_nvme_data_units_read{disk="/dev/nvme0n1"} 864491031
smartmon_nvme_data_units_written{disk="/dev/nvme0n1"} 2081577770
smartmon_nvme_host_reads{disk="/dev/nvme0n1"} 8516773968
smartmon_nvme_host_writes{disk="/dev/nvme0n1"} 17833259800
smartmon_nvme_media_errors{disk="/dev/nvme0n1"} 0
smartmon_nvme_num_err_log_entries{disk="/dev/nvme0n1"} 1
smartmon_nvme_percentage_used{disk="/dev/nvme0n1"} 11
smartmon_nvme_power_cycles{disk="/dev/nvme0n1"} 101
smartmon_nvme_power_on_hours{disk="/dev/nvme0n1"} 24521
smartmon_nvme_temperature_sensors{disk="/dev/nvme0n1",id="0"} 38
smartmon_nvme_temperature_sensors{disk="/dev/nvme0n1",id="1"} 32
smartmon_nvme_temperature{disk="/dev/nvme0n1"} 30
smartmon_nvme_unsafe_shutdowns{disk="/dev/nvme0n1"} 5
smartmon_nvme_warning_temp_time{disk="/dev/nvme0n1"} 0
smartmon_power_cycle_count{disk="/dev/nvme0n1"} 101
smartmon_power_on_hours{disk="/dev/nvme0n1"} 24521
smartmon_scrape_success{disk="/dev/nvme0n1"} 1
smartmon_smart_status_passed{disk="/dev/nvme0n1"} 1
smartmon_temperature_current_celsius{disk="/dev/nvme0n1"} 30
smartmon_user_capacity_blocks{disk="/dev/nvme0n1"} 1875385008
smartmon_user_capacity_bytes{disk="/dev/nvme0n1"} 960197124096
""".strip()


@pytest.fixture
def smartctl_nvme_data():
    return {
        "json_format_version": [1, 0],
        "smartctl": {
            "version": [7, 4],
            "pre_release": False,
            "svn_revision": "5530",
            "platform_info": "x86_64-linux-6.14.0-29-generic",
            "build_info": "(local build)",
            "argv": [
                "smartctl",
                "--json",
                "--all",
                "-d",
                "nvme",
                "-T",
                "permissive",
                "/dev/nvme0n1",
            ],
            "messages": [
                {
                    "string": "Read Self-test Log failed: Invalid Field in Command (0x2002)",
                    "severity": "error",
                }
            ],
            "exit_status": 4,
        },
        "local_time": {"time_t": 1761601129, "asctime": "Tue Oct 28 00:38:49 2025 MSK"},
        "device": {
            "name": "/dev/nvme0n1",
            "info_name": "/dev/nvme0n1",
            "type": "nvme",
            "protocol": "NVMe",
        },
        "model_name": "Micron_7300_MTFDHBE960TDF",
        "serial_number": "20412CBC17C8",
        "firmware_version": "95420280",
        "nvme_pci_vendor": {"id": 4932, "subsystem_id": 4932},
        "nvme_ieee_oui_identifier": 41077,
        "nvme_total_capacity": 960197124096,
        "nvme_unallocated_capacity": 0,
        "nvme_controller_id": 1,
        "nvme_version": {"string": "1.3", "value": 66304},
        "nvme_number_of_namespaces": 1,
        "nvme_namespaces": [
            {
                "id": 1,
                "size": {"blocks": 1875385008, "bytes": 960197124096},
                "capacity": {"blocks": 1875385008, "bytes": 960197124096},
                "utilization": {"blocks": 1875385008, "bytes": 960197124096},
                "formatted_lba_size": 512,
                "eui64": {"oui": 41077, "ext_id": 5045491656},
            }
        ],
        "user_capacity": {"blocks": 1875385008, "bytes": 960197124096},
        "logical_block_size": 512,
        "smart_support": {"available": True, "enabled": True},
        "smart_status": {"passed": True, "nvme": {"value": 0}},
        "nvme_smart_health_information_log": {
            "critical_warning": 0,
            "temperature": 30,
            "available_spare": 100,
            "available_spare_threshold": 5,
            "percentage_used": 11,
            "data_units_read": 864491031,
            "data_units_written": 2081577770,
            "host_reads": 8516773968,
            "host_writes": 17833259800,
            "controller_busy_time": 1089118,
            "power_cycles": 101,
            "power_on_hours": 24521,
            "unsafe_shutdowns": 5,
            "media_errors": 0,
            "num_err_log_entries": 1,
            "warning_temp_time": 0,
            "critical_comp_time": 0,
            "temperature_sensors": [38, 32],
        },
        "temperature": {"current": 30},
        "power_cycle_count": 101,
        "power_on_time": {"hours": 24521},
        "nvme_error_information_log": {
            "size": 63,
            "read": 16,
            "unread": 0,
            "table": [
                {
                    "error_count": 1,
                    "submission_queue_id": 0,
                    "command_id": 0,
                    "status_field": {
                        "value": 2048,
                        "do_not_retry": False,
                        "status_code_type": 0,
                        "status_code": 0,
                        "string": "Successful Completion",
                    },
                    "phase_tag": True,
                    "parm_error_location": 42,
                    "nsid": 0,
                }
            ],
        },
    }


@pytest.fixture
def smartctl_ssd_data():
    return {
        "json_format_version": [1, 0],
        "smartctl": {
            "version": [7, 4],
            "pre_release": False,
            "svn_revision": "5530",
            "platform_info": "x86_64-linux-6.14.0-29-generic",
            "build_info": "(local build)",
            "argv": [
                "smartctl",
                "--json",
                "--all",
                "-d",
                "sat",
                "-T",
                "permissive",
                "/dev/nvme0n1",
            ],
            "drive_database_version": {"string": "7.3/5528"},
            "exit_status": 0,
        },
        "local_time": {"time_t": 1761601630, "asctime": "Tue Oct 28 00:47:10 2025 MSK"},
        "device": {
            "name": "/dev/nvme0n1",
            "info_name": "/dev/nvme0n1 [SAT]",
            "type": "sat",
            "protocol": "ATA",
        },
        "model_family": "Micron 5100 / 52x0 / 5300 / 5400 SSDs",
        "model_name": "Micron_5300_MTFDDAK960TDS",
        "serial_number": "201527B30B75",
        "wwn": {"naa": 5, "oui": 41077, "id": 4961012597},
        "firmware_version": "D3MU001",
        "user_capacity": {"blocks": 1875385008, "bytes": 960197124096},
        "logical_block_size": 512,
        "physical_block_size": 4096,
        "rotation_rate": 0,
        "form_factor": {"ata_value": 3, "name": "2.5 inches"},
        "trim": {"supported": True, "deterministic": True, "zeroed": True},
        "in_smartctl_database": True,
        "ata_version": {
            "string": "ACS-4 (minor revision not indicated)",
            "major_value": 4088,
            "minor_value": 65535,
        },
        "sata_version": {"string": "SATA 3.3", "value": 511},
        "interface_speed": {
            "max": {
                "sata_value": 14,
                "string": "6.0 Gb/s",
                "units_per_second": 60,
                "bits_per_unit": 100000000,
            },
            "current": {
                "sata_value": 3,
                "string": "6.0 Gb/s",
                "units_per_second": 60,
                "bits_per_unit": 100000000,
            },
        },
        "smart_support": {"available": True, "enabled": True},
        "smart_status": {"passed": True},
        "ata_smart_data": {
            "offline_data_collection": {
                "status": {"value": 0, "string": "was never started"},
                "completion_seconds": 3348,
            },
            "self_test": {
                "status": {
                    "value": 0,
                    "string": "completed without error",
                    "passed": True,
                },
                "polling_minutes": {"short": 2, "extended": 8, "conveyance": 3},
            },
            "capabilities": {
                "values": [123, 3],
                "exec_offline_immediate_supported": True,
                "offline_is_aborted_upon_new_cmd": False,
                "offline_surface_scan_supported": True,
                "self_tests_supported": True,
                "conveyance_self_test_supported": True,
                "selective_self_test_supported": True,
                "attribute_autosave_enabled": True,
                "error_logging_supported": True,
                "gp_logging_supported": True,
            },
        },
        "ata_sct_capabilities": {
            "value": 53,
            "error_recovery_control_supported": False,
            "feature_control_supported": True,
            "data_table_supported": True,
        },
        "ata_smart_attributes": {
            "revision": 16,
            "table": [
                {
                    "id": 1,
                    "name": "Raw_Read_Error_Rate",
                    "value": 100,
                    "worst": 100,
                    "thresh": 50,
                    "when_failed": "",
                    "flags": {
                        "value": 47,
                        "string": "POSR-K ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": False,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 5,
                    "name": "Reallocated_Sector_Ct",
                    "value": 100,
                    "worst": 100,
                    "thresh": 1,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 1, "string": "1"},
                },
                {
                    "id": 9,
                    "name": "Power_On_Hours",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 23704, "string": "23704"},
                },
                {
                    "id": 12,
                    "name": "Power_Cycle_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 1,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 74, "string": "74"},
                },
                {
                    "id": 170,
                    "name": "Reserved_Block_Pct",
                    "value": 100,
                    "worst": 100,
                    "thresh": 10,
                    "when_failed": "",
                    "flags": {
                        "value": 51,
                        "string": "PO--CK ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 1, "string": "1"},
                },
                {
                    "id": 171,
                    "name": "Program_Fail_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 2, "string": "2"},
                },
                {
                    "id": 172,
                    "name": "Erase_Fail_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 1,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 173,
                    "name": "Avg_Block-Erase_Count",
                    "value": 95,
                    "worst": 95,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 344, "string": "344"},
                },
                {
                    "id": 174,
                    "name": "Unexpect_Power_Loss_Ct",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 11, "string": "11"},
                },
                {
                    "id": 183,
                    "name": "SATA_Int_Downshift_Ct",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 184,
                    "name": "End-to-End_Error",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 187,
                    "name": "Reported_Uncorrect",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 188,
                    "name": "Command_Timeout",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 71, "string": "71"},
                },
                {
                    "id": 194,
                    "name": "Temperature_Celsius",
                    "value": 76,
                    "worst": 61,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 34,
                        "string": "-O---K ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": False,
                        "auto_keep": True,
                    },
                    "raw": {"value": 167504445464, "string": "24 (Min/Max 11/39)"},
                },
                {
                    "id": 195,
                    "name": "Hardware_ECC_Recovered",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 196,
                    "name": "Reallocated_Event_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 1, "string": "1"},
                },
                {
                    "id": 197,
                    "name": "Current_Pending_Sector",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 198,
                    "name": "Offline_Uncorrectable",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 48,
                        "string": "----CK ",
                        "prefailure": False,
                        "updated_online": False,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 199,
                    "name": "UDMA_CRC_Error_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 202,
                    "name": "Percent_Lifetime_Remain",
                    "value": 95,
                    "worst": 95,
                    "thresh": 1,
                    "when_failed": "",
                    "flags": {
                        "value": 48,
                        "string": "----CK ",
                        "prefailure": False,
                        "updated_online": False,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 5, "string": "5"},
                },
                {
                    "id": 206,
                    "name": "Write_Error_Rate",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 14,
                        "string": "-OSR-- ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 2, "string": "2"},
                },
                {
                    "id": 246,
                    "name": "Total_LBAs_Written",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 411311485092, "string": "411311485092"},
                },
                {
                    "id": 247,
                    "name": "Host_Program_Page_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 12853495812, "string": "12853495812"},
                },
                {
                    "id": 248,
                    "name": "Bckgnd_Program_Page_Cnt",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 15362505983, "string": "15362505983"},
                },
                {
                    "id": 180,
                    "name": "Unused_Rsvd_Blk_Cnt_Tot",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 51,
                        "string": "PO--CK ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 2982, "string": "2982"},
                },
                {
                    "id": 210,
                    "name": "RAIN_Success_Recovered",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 24, "string": "24"},
                },
                {
                    "id": 211,
                    "name": "Integ_Scan_Complete_Cnt",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 208, "string": "208"},
                },
                {
                    "id": 212,
                    "name": "Integ_Scan_Folding_Cnt",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 50,
                        "string": "-O--CK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 1, "string": "1"},
                },
            ],
        },
        "power_on_time": {"hours": 23704},
        "power_cycle_count": 74,
        "temperature": {"current": 24},
        "ata_smart_error_log": {"summary": {"revision": 1, "count": 0}},
        "ata_smart_self_test_log": {"standard": {"revision": 1, "count": 0}},
        "ata_smart_selective_self_test_log": {
            "revision": 1,
            "table": [
                {
                    "lba_min": 0,
                    "lba_max": 0,
                    "status": {"value": 0, "string": "Not_testing"},
                },
                {
                    "lba_min": 0,
                    "lba_max": 0,
                    "status": {"value": 0, "string": "Not_testing"},
                },
                {
                    "lba_min": 0,
                    "lba_max": 0,
                    "status": {"value": 0, "string": "Not_testing"},
                },
                {
                    "lba_min": 0,
                    "lba_max": 0,
                    "status": {"value": 0, "string": "Not_testing"},
                },
                {
                    "lba_min": 0,
                    "lba_max": 0,
                    "status": {"value": 0, "string": "Not_testing"},
                },
            ],
            "flags": {"value": 0, "remainder_scan_enabled": False},
            "power_up_scan_resume_minutes": 0,
        },
    }


@pytest.fixture
def expected_smartctl_nvme2():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# TYPE smartmon_collector_version gauge
smartmon_collector_version{version="0.0.1"} 1
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_smartctl_version gauge
smartmon_nvme_data_units_read{disk="/dev/nvme0n1"} 25557723
smartmon_logical_block_size_bytes{disk="/dev/nvme0n1"} 512
smartmon_power_cycle_count{disk="/dev/nvme0n1"} 91
smartmon_nvme_host_writes{disk="/dev/nvme0n1"} 1087861784
smartmon_nvme_available_spare_threshold{disk="/dev/nvme0n1"} 25
smartmon_nvme_available_spare{disk="/dev/nvme0n1"} 100
smartmon_info{disk="/dev/nvme0n1",device_type="nvme",serial_number="2N2029AJB1DW",model_name="XPG GAMMIX S70 BLADE"} 1
smartmon_local_time_t{disk="/dev/nvme0n1"} 1761612558
smartmon_smartctl_version{version="7.5"} 1
smartmon_nvme_nsid{disk="/dev/nvme0n1"} -1
smartmon_temperature_current_celsius{disk="/dev/nvme0n1"} 24
smartmon_power_on_hours{disk="/dev/nvme0n1"} 1521
smartmon_nvme_power_cycles{disk="/dev/nvme0n1"} 91
smartmon_nvme_unsafe_shutdowns{disk="/dev/nvme0n1"} 2
smartmon_nvme_num_err_log_entries{disk="/dev/nvme0n1"} 0
smartmon_nvme_power_on_hours{disk="/dev/nvme0n1"} 1521
smartmon_user_capacity_bytes{disk="/dev/nvme0n1"} 1024209543168
smartmon_nvme_data_units_written{disk="/dev/nvme0n1"} 78313645
smartmon_nvme_temperature{disk="/dev/nvme0n1"} 24
smartmon_nvme_temperature_sensors{disk="/dev/nvme0n1",id="0"} 24
smartmon_nvme_percentage_used{disk="/dev/nvme0n1"} 3
smartmon_user_capacity_blocks{disk="/dev/nvme0n1"} 2000409264
smartmon_nvme_host_reads{disk="/dev/nvme0n1"} 737378465
smartmon_nvme_controller_busy_time{disk="/dev/nvme0n1"} 549
smartmon_nvme_critical_comp_time{disk="/dev/nvme0n1"} 0
smartmon_nvme_critical_warning{disk="/dev/nvme0n1"} 0
smartmon_nvme_media_errors{disk="/dev/nvme0n1"} 0
smartmon_nvme_warning_temp_time{disk="/dev/nvme0n1"} 0
smartmon_scrape_success{disk="/dev/nvme0n1"} 1
smartmon_smart_status_passed{disk="/dev/nvme0n1"} 1
""".strip()


@pytest.fixture
def smartctl_nvme_data2():
    return {
        "json_format_version": [1, 0],
        "smartctl": {
            "version": [7, 5],
            "pre_release": False,
            "svn_revision": "5714",
            "platform_info": "x86_64-linux-6.16.10-arch1-1",
            "build_info": "(local build)",
            "argv": ["smartctl", "--json", "--all", "/dev/nvme0n1"],
            "messages": [
                {
                    "string": "Read 16 entries from Error Information Log failed: PRP Offset Invalid (0x013)",
                    "severity": "error",
                }
            ],
            "exit_status": 4,
        },
        "local_time": {"time_t": 1761612558, "asctime": "Tue Oct 28 03:49:18 2025 MSK"},
        "device": {
            "name": "/dev/nvme0n1",
            "info_name": "/dev/nvme0n1",
            "type": "nvme",
            "protocol": "NVMe",
        },
        "model_name": "XPG GAMMIX S70 BLADE",
        "serial_number": "2N2029AJB1DW",
        "firmware_version": "3.2.F.83",
        "nvme_pci_vendor": {"id": 7361, "subsystem_id": 7361},
        "nvme_ieee_oui_identifier": 7371800,
        "nvme_controller_id": 0,
        "nvme_version": {"string": "1.4", "value": 66560},
        "nvme_number_of_namespaces": 1,
        "nvme_namespaces": [
            {
                "id": 1,
                "size": {"blocks": 2000409264, "bytes": 1024209543168},
                "capacity": {"blocks": 2000409264, "bytes": 1024209543168},
                "utilization": {"blocks": 2000409264, "bytes": 1024209543168},
                "formatted_lba_size": 512,
                "eui64": {"oui": 7371800, "ext_id": 138137350608},
                "features": {
                    "value": 0,
                    "thin_provisioning": False,
                    "na_fields": False,
                    "dealloc_or_unwritten_block_error": False,
                    "uid_reuse": False,
                    "np_fields": False,
                    "other": 0,
                },
                "lba_formats": [
                    {
                        "formatted": True,
                        "data_bytes": 512,
                        "metadata_bytes": 0,
                        "relative_performance": 0,
                    }
                ],
            }
        ],
        "user_capacity": {"blocks": 2000409264, "bytes": 1024209543168},
        "logical_block_size": 512,
        "smart_support": {"available": True, "enabled": True},
        "nvme_firmware_update_capabilities": {
            "value": 14,
            "slots": 7,
            "first_slot_is_read_only": False,
            "activiation_without_reset": False,
            "multiple_update_detection": False,
            "other": 0,
        },
        "nvme_optional_admin_commands": {
            "value": 22,
            "security_send_receive": False,
            "format_nvm": True,
            "firmware_download": True,
            "namespace_management": False,
            "self_test": True,
            "directives": False,
            "mi_send_receive": False,
            "virtualization_management": False,
            "doorbell_buffer_config": False,
            "get_lba_status": False,
            "command_and_feature_lockdown": False,
            "other": 0,
        },
        "nvme_optional_nvm_commands": {
            "value": 20,
            "compare": False,
            "write_uncorrectable": False,
            "dataset_management": True,
            "write_zeroes": False,
            "save_select_feature_nonzero": True,
            "reservations": False,
            "timestamp": False,
            "verify": False,
            "copy": False,
            "other": 0,
        },
        "nvme_log_page_attributes": {
            "value": 14,
            "smart_health_per_namespace": False,
            "commands_effects_log": True,
            "extended_get_log_page_cmd": True,
            "telemetry_log": True,
            "persistent_event_log": False,
            "supported_log_pages_log": False,
            "telemetry_data_area_4": False,
            "other": 0,
        },
        "nvme_maximum_data_transfer_pages": 512,
        "nvme_composite_temperature_threshold": {"warning": 100, "critical": 110},
        "temperature": {"op_limit_max": 100, "critical_limit_max": 110, "current": 24},
        "nvme_power_states": [
            {
                "non_operational_state": False,
                "relative_read_latency": 0,
                "relative_read_throughput": 0,
                "relative_write_latency": 0,
                "relative_write_throughput": 0,
                "entry_latency_us": 5,
                "exit_latency_us": 5,
                "max_power": {"value": 350, "scale": 2, "units_per_watt": 100},
            },
            {
                "non_operational_state": False,
                "relative_read_latency": 1,
                "relative_read_throughput": 1,
                "relative_write_latency": 1,
                "relative_write_throughput": 1,
                "entry_latency_us": 50,
                "exit_latency_us": 100,
                "max_power": {"value": 330, "scale": 2, "units_per_watt": 100},
            },
            {
                "non_operational_state": False,
                "relative_read_latency": 2,
                "relative_read_throughput": 2,
                "relative_write_latency": 2,
                "relative_write_throughput": 2,
                "entry_latency_us": 50,
                "exit_latency_us": 200,
                "max_power": {"value": 280, "scale": 2, "units_per_watt": 100},
            },
            {
                "non_operational_state": True,
                "relative_read_latency": 3,
                "relative_read_throughput": 3,
                "relative_write_latency": 3,
                "relative_write_throughput": 3,
                "entry_latency_us": 500,
                "exit_latency_us": 7500,
                "max_power": {"value": 1700, "scale": 1, "units_per_watt": 10000},
            },
            {
                "non_operational_state": True,
                "relative_read_latency": 4,
                "relative_read_throughput": 4,
                "relative_write_latency": 4,
                "relative_write_throughput": 4,
                "entry_latency_us": 2000,
                "exit_latency_us": 70000,
                "max_power": {"value": 200, "scale": 1, "units_per_watt": 10000},
            },
        ],
        "smart_status": {"passed": True, "nvme": {"value": 0}},
        "nvme_smart_health_information_log": {
            "nsid": -1,
            "critical_warning": 0,
            "temperature": 24,
            "available_spare": 100,
            "available_spare_threshold": 25,
            "percentage_used": 3,
            "data_units_read": 25557723,
            "data_units_written": 78313645,
            "host_reads": 737378465,
            "host_writes": 1087861784,
            "controller_busy_time": 549,
            "power_cycles": 91,
            "power_on_hours": 1521,
            "unsafe_shutdowns": 2,
            "media_errors": 0,
            "num_err_log_entries": 0,
            "warning_temp_time": 0,
            "critical_comp_time": 0,
            "temperature_sensors": [24],
        },
        "spare_available": {"current_percent": 100, "threshold_percent": 25},
        "endurance_used": {"current_percent": 3},
        "power_cycle_count": 91,
        "power_on_time": {"hours": 1521},
    }
