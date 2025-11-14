import pytest


@pytest.fixture
def expected_smartctl_hdd():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_collector_version gauge
# TYPE smartmon_smartctl_version gauge
smartmon_g_sense_error_rate_raw_value{disk="/dev/sda",smart_id="191",serial_number="Z1W26F6S"} 0
smartmon_udma_crc_error_count_value{disk="/dev/sda",smart_id="199",serial_number="Z1W26F6S"} 200
smartmon_seek_error_rate_raw_value{disk="/dev/sda",smart_id="7",serial_number="Z1W26F6S"} 756385633
smartmon_smartctl_version{version="7.5"} 1
smartmon_collector_version{version="0.0.1"} 1
smartmon_spin_retry_count_value{disk="/dev/sda",smart_id="10",serial_number="Z1W26F6S"} 100
smartmon_reallocated_sector_ct_value{disk="/dev/sda",smart_id="5",serial_number="Z1W26F6S"} 100
smartmon_user_capacity_blocks{disk="/dev/sda"} 1953525168
smartmon_load_cycle_count_raw_string_value{disk="/dev/sda",smart_id="193",serial_number="Z1W26F6S"} 3719
smartmon_reallocated_sector_ct_raw_value{disk="/dev/sda",smart_id="5",serial_number="Z1W26F6S"} 0
smartmon_spin_up_time_raw_value{disk="/dev/sda",smart_id="3",serial_number="Z1W26F6S"} 0
smartmon_hardware_ecc_recovered_raw_string_value{disk="/dev/sda",smart_id="195",serial_number="Z1W26F6S"} 146093800
smartmon_reported_uncorrect_raw_value{disk="/dev/sda",smart_id="187",serial_number="Z1W26F6S"} 0
smartmon_power_off_retract_count_raw_value{disk="/dev/sda",smart_id="192",serial_number="Z1W26F6S"} 22
smartmon_airflow_temperature_cel_raw_value{disk="/dev/sda",smart_id="190",serial_number="Z1W26F6S"} 471466012
smartmon_reported_uncorrect_raw_string_value{disk="/dev/sda",smart_id="187",serial_number="Z1W26F6S"} 0
smartmon_offline_uncorrectable_raw_value{disk="/dev/sda",smart_id="198",serial_number="Z1W26F6S"} 0
smartmon_temperature_current_celsius{disk="/dev/sda"} 28
smartmon_raw_read_error_rate_value{disk="/dev/sda",smart_id="1",serial_number="Z1W26F6S"} 81
smartmon_smart_status_passed{disk="/dev/sda"} 1
smartmon_power_on_hours_raw_string_value{disk="/dev/sda",smart_id="9",serial_number="Z1W26F6S"} 10829
smartmon_load_cycle_count_value{disk="/dev/sda",smart_id="193",serial_number="Z1W26F6S"} 99
smartmon_start_stop_count_raw_value{disk="/dev/sda",smart_id="4",serial_number="Z1W26F6S"} 41
smartmon_power_cycle_count{disk="/dev/sda"} 41
smartmon_g_sense_error_rate_value{disk="/dev/sda",smart_id="191",serial_number="Z1W26F6S"} 100
smartmon_reported_uncorrect_value{disk="/dev/sda",smart_id="187",serial_number="Z1W26F6S"} 100
smartmon_raw_read_error_rate_raw_value{disk="/dev/sda",smart_id="1",serial_number="Z1W26F6S"} 146093800
smartmon_current_pending_sector_raw_string_value{disk="/dev/sda",smart_id="197",serial_number="Z1W26F6S"} 0
smartmon_spin_up_time_value{disk="/dev/sda",smart_id="3",serial_number="Z1W26F6S"} 96
smartmon_high_fly_writes_value{disk="/dev/sda",smart_id="189",serial_number="Z1W26F6S"} 100
smartmon_offline_uncorrectable_raw_string_value{disk="/dev/sda",smart_id="198",serial_number="Z1W26F6S"} 0
smartmon_airflow_temperature_cel_value{disk="/dev/sda",smart_id="190",serial_number="Z1W26F6S"} 72
smartmon_spin_up_time_raw_string_value{disk="/dev/sda",smart_id="3",serial_number="Z1W26F6S"} 0
smartmon_end_to_end_error_value{disk="/dev/sda",smart_id="184",serial_number="Z1W26F6S"} 100
smartmon_spin_retry_count_raw_string_value{disk="/dev/sda",smart_id="10",serial_number="Z1W26F6S"} 0
smartmon_start_stop_count_value{disk="/dev/sda",smart_id="4",serial_number="Z1W26F6S"} 100
smartmon_physical_block_size_bytes{disk="/dev/sda"} 512
smartmon_g_sense_error_rate_raw_string_value{disk="/dev/sda",smart_id="191",serial_number="Z1W26F6S"} 0
smartmon_offline_uncorrectable_value{disk="/dev/sda",smart_id="198",serial_number="Z1W26F6S"} 100
smartmon_start_stop_count_raw_string_value{disk="/dev/sda",smart_id="4",serial_number="Z1W26F6S"} 41
smartmon_current_pending_sector_raw_value{disk="/dev/sda",smart_id="197",serial_number="Z1W26F6S"} 0
smartmon_high_fly_writes_raw_value{disk="/dev/sda",smart_id="189",serial_number="Z1W26F6S"} 0
smartmon_command_timeout_value{disk="/dev/sda",smart_id="188",serial_number="Z1W26F6S"} 100
smartmon_load_cycle_count_raw_value{disk="/dev/sda",smart_id="193",serial_number="Z1W26F6S"} 3719
smartmon_udma_crc_error_count_raw_string_value{disk="/dev/sda",smart_id="199",serial_number="Z1W26F6S"} 0
smartmon_info{disk="/dev/sda",device_type="hdd",serial_number="Z1W26F6S",model_name="ST1000NM0033-9ZM173"} 1
smartmon_seek_error_rate_raw_string_value{disk="/dev/sda",smart_id="7",serial_number="Z1W26F6S"} 756385633
smartmon_temperature_celsius_value{disk="/dev/sda",smart_id="194",serial_number="Z1W26F6S"} 28
smartmon_raw_read_error_rate_raw_string_value{disk="/dev/sda",smart_id="1",serial_number="Z1W26F6S"} 146093800
smartmon_local_time_t{disk="/dev/sda"} 1761614261
smartmon_logical_block_size_bytes{disk="/dev/sda"} 512
smartmon_power_off_retract_count_value{disk="/dev/sda",smart_id="192",serial_number="Z1W26F6S"} 100
smartmon_power_cycle_count_raw_value{disk="/dev/sda",smart_id="12",serial_number="Z1W26F6S"} 41
smartmon_seek_error_rate_value{disk="/dev/sda",smart_id="7",serial_number="Z1W26F6S"} 88
smartmon_power_on_hours_value{disk="/dev/sda",smart_id="9",serial_number="Z1W26F6S"} 88
smartmon_power_cycle_count_value{disk="/dev/sda",smart_id="12",serial_number="Z1W26F6S"} 100
smartmon_power_on_hours_raw_value{disk="/dev/sda",smart_id="9",serial_number="Z1W26F6S"} 10829
smartmon_udma_crc_error_count_raw_value{disk="/dev/sda",smart_id="199",serial_number="Z1W26F6S"} 0
smartmon_user_capacity_bytes{disk="/dev/sda"} 1000204886016
smartmon_scrape_success{disk="/dev/sda"} 1
smartmon_airflow_temperature_cel_raw_string_value{disk="/dev/sda",smart_id="190",serial_number="Z1W26F6S"} 28
smartmon_hardware_ecc_recovered_raw_value{disk="/dev/sda",smart_id="195",serial_number="Z1W26F6S"} 146093800
smartmon_temperature_celsius_raw_string_value{disk="/dev/sda",smart_id="194",serial_number="Z1W26F6S"} 28
smartmon_spin_retry_count_raw_value{disk="/dev/sda",smart_id="10",serial_number="Z1W26F6S"} 0
smartmon_power_on_hours{disk="/dev/sda"} 10829
smartmon_end_to_end_error_raw_value{disk="/dev/sda",smart_id="184",serial_number="Z1W26F6S"} 0
smartmon_end_to_end_error_raw_string_value{disk="/dev/sda",smart_id="184",serial_number="Z1W26F6S"} 0
smartmon_temperature_celsius_raw_value{disk="/dev/sda",smart_id="194",serial_number="Z1W26F6S"} 55834574876
smartmon_power_off_retract_count_raw_string_value{disk="/dev/sda",smart_id="192",serial_number="Z1W26F6S"} 22
smartmon_command_timeout_raw_value{disk="/dev/sda",smart_id="188",serial_number="Z1W26F6S"} 0
smartmon_high_fly_writes_raw_string_value{disk="/dev/sda",smart_id="189",serial_number="Z1W26F6S"} 0
smartmon_reallocated_sector_ct_raw_string_value{disk="/dev/sda",smart_id="5",serial_number="Z1W26F6S"} 0
smartmon_current_pending_sector_value{disk="/dev/sda",smart_id="197",serial_number="Z1W26F6S"} 100
smartmon_command_timeout_raw_string_value{disk="/dev/sda",smart_id="188",serial_number="Z1W26F6S"} 0
smartmon_hardware_ecc_recovered_value{disk="/dev/sda",smart_id="195",serial_number="Z1W26F6S"} 21
smartmon_power_cycle_count_raw_string_value{disk="/dev/sda",smart_id="12",serial_number="Z1W26F6S"} 41
""".strip()


@pytest.fixture
def smartctl_hdd_data():
    return {
        "json_format_version": [1, 0],
        "smartctl": {
            "version": [7, 5],
            "pre_release": False,
            "svn_revision": "5714",
            "platform_info": "x86_64-linux-6.16.10-arch1-1",
            "build_info": "(local build)",
            "argv": ["smartctl", "--json", "--all", "/dev/sdc"],
            "drive_database_version": {"string": "7.5/5706"},
            "exit_status": 0,
        },
        "local_time": {"time_t": 1761614261, "asctime": "Tue Oct 28 04:17:41 2025 MSK"},
        "device": {
            "name": "/dev/sdc",
            "info_name": "/dev/sdc [SAT]",
            "type": "sat",
            "protocol": "ATA",
        },
        "model_family": "Seagate Constellation ES.3",
        "model_name": "ST1000NM0033-9ZM173",
        "serial_number": "Z1W26F6S",
        "wwn": {"naa": 5, "oui": 3152, "id": 1729326833},
        "firmware_version": "SN04",
        "user_capacity": {"blocks": 1953525168, "bytes": 1000204886016},
        "logical_block_size": 512,
        "physical_block_size": 512,
        "rotation_rate": 7200,
        "form_factor": {"ata_value": 2, "name": "3.5 inches"},
        "trim": {"supported": False},
        "in_smartctl_database": True,
        "ata_version": {
            "string": "ACS-2 (minor revision not indicated)",
            "major_value": 1008,
            "minor_value": 0,
        },
        "sata_version": {"string": "SATA 3.0", "value": 32},
        "interface_speed": {
            "max": {
                "sata_value": 14,
                "string": "6.0 Gb/s",
                "units_per_second": 60,
                "bits_per_unit": 100000000,
            },
            "current": {
                "sata_value": 2,
                "string": "3.0 Gb/s",
                "units_per_second": 30,
                "bits_per_unit": 100000000,
            },
        },
        "smart_support": {"available": True, "enabled": True},
        "smart_status": {"passed": True},
        "ata_smart_data": {
            "offline_data_collection": {
                "status": {
                    "value": 130,
                    "string": "was completed without error",
                    "passed": True,
                },
                "completion_seconds": 600,
            },
            "self_test": {
                "status": {
                    "value": 0,
                    "string": "completed without error",
                    "passed": True,
                },
                "polling_minutes": {"short": 1, "extended": 124, "conveyance": 2},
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
            "value": 20669,
            "error_recovery_control_supported": True,
            "feature_control_supported": True,
            "data_table_supported": True,
        },
        "ata_smart_attributes": {
            "revision": 10,
            "table": [
                {
                    "id": 1,
                    "name": "Raw_Read_Error_Rate",
                    "value": 81,
                    "worst": 63,
                    "thresh": 44,
                    "when_failed": "",
                    "flags": {
                        "value": 15,
                        "string": "POSR-- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 146093800, "string": "146093800"},
                },
                {
                    "id": 3,
                    "name": "Spin_Up_Time",
                    "value": 96,
                    "worst": 96,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 3,
                        "string": "PO---- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 4,
                    "name": "Start_Stop_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 20,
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
                    "raw": {"value": 41, "string": "41"},
                },
                {
                    "id": 5,
                    "name": "Reallocated_Sector_Ct",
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
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 7,
                    "name": "Seek_Error_Rate",
                    "value": 88,
                    "worst": 60,
                    "thresh": 30,
                    "when_failed": "",
                    "flags": {
                        "value": 15,
                        "string": "POSR-- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 756385633, "string": "756385633"},
                },
                {
                    "id": 9,
                    "name": "Power_On_Hours",
                    "value": 88,
                    "worst": 11,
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
                    "raw": {"value": 10829, "string": "10829"},
                },
                {
                    "id": 10,
                    "name": "Spin_Retry_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 97,
                    "when_failed": "",
                    "flags": {
                        "value": 19,
                        "string": "PO--C- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": False,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 12,
                    "name": "Power_Cycle_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 20,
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
                    "raw": {"value": 41, "string": "41"},
                },
                {
                    "id": 184,
                    "name": "End-to-End_Error",
                    "value": 100,
                    "worst": 100,
                    "thresh": 99,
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
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 189,
                    "name": "High_Fly_Writes",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 58,
                        "string": "-O-RCK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": True,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 190,
                    "name": "Airflow_Temperature_Cel",
                    "value": 72,
                    "worst": 63,
                    "thresh": 45,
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
                    "raw": {"value": 471466012, "string": "28 (Min/Max 26/28)"},
                },
                {
                    "id": 191,
                    "name": "G-Sense_Error_Rate",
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
                    "id": 192,
                    "name": "Power-Off_Retract_Count",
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
                    "raw": {"value": 22, "string": "22"},
                },
                {
                    "id": 193,
                    "name": "Load_Cycle_Count",
                    "value": 99,
                    "worst": 99,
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
                    "raw": {"value": 3719, "string": "3719"},
                },
                {
                    "id": 194,
                    "name": "Temperature_Celsius",
                    "value": 28,
                    "worst": 40,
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
                    "raw": {"value": 55834574876, "string": "28 (0 13 0 0 0)"},
                },
                {
                    "id": 195,
                    "name": "Hardware_ECC_Recovered",
                    "value": 21,
                    "worst": 9,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 26,
                        "string": "-O-RC- ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": True,
                        "event_count": True,
                        "auto_keep": False,
                    },
                    "raw": {"value": 146093800, "string": "146093800"},
                },
                {
                    "id": 197,
                    "name": "Current_Pending_Sector",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 18,
                        "string": "-O--C- ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": False,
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
                        "value": 16,
                        "string": "----C- ",
                        "prefailure": False,
                        "updated_online": False,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": False,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 199,
                    "name": "UDMA_CRC_Error_Count",
                    "value": 200,
                    "worst": 200,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 62,
                        "string": "-OSRCK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
            ],
        },
        "spare_available": {"current_percent": 100, "threshold_percent": 10},
        "power_on_time": {"hours": 10829},
        "power_cycle_count": 41,
        "temperature": {"current": 28},
        "ata_smart_error_log": {"summary": {"revision": 1, "count": 0}},
        "ata_smart_self_test_log": {
            "standard": {
                "revision": 1,
                "table": [
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10450,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10426,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10402,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10378,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10354,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10330,
                    },
                    {
                        "type": {"value": 2, "string": "Extended offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10312,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10306,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10282,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10258,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10234,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10210,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10186,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10162,
                    },
                    {
                        "type": {"value": 2, "string": "Extended offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10144,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10138,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10114,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10090,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10066,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10042,
                    },
                    {
                        "type": {"value": 1, "string": "Short offline"},
                        "status": {
                            "value": 0,
                            "string": "Completed without error",
                            "passed": True,
                        },
                        "lifetime_hours": 10018,
                    },
                ],
                "count": 21,
                "error_count_total": 0,
                "error_count_outdated": 0,
            }
        },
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


import pytest


@pytest.fixture
def expected_smartctl_hdd2():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_collector_version gauge
# TYPE smartmon_smartctl_version gauge
smartmon_temperature_celsius_raw_value{disk="/dev/sda",smart_id="194",serial_number="ZA25ZDR9"} 47244640281
smartmon_airflow_temperature_cel_value{disk="/dev/sda",smart_id="190",serial_number="ZA25ZDR9"} 75
smartmon_spin_retry_count_raw_value{disk="/dev/sda",smart_id="10",serial_number="ZA25ZDR9"} 0
smartmon_raw_read_error_rate_raw_string_value{disk="/dev/sda",smart_id="1",serial_number="ZA25ZDR9"} 204595109
smartmon_end_to_end_error_raw_string_value{disk="/dev/sda",smart_id="184",serial_number="ZA25ZDR9"} 0
smartmon_total_lbas_read_value{disk="/dev/sda",smart_id="242",serial_number="ZA25ZDR9"} 100
smartmon_high_fly_writes_raw_value{disk="/dev/sda",smart_id="189",serial_number="ZA25ZDR9"} 13
smartmon_spin_retry_count_raw_string_value{disk="/dev/sda",smart_id="10",serial_number="ZA25ZDR9"} 0
smartmon_reallocated_sector_ct_value{disk="/dev/sda",smart_id="5",serial_number="ZA25ZDR9"} 100
smartmon_total_lbas_written_raw_string_value{disk="/dev/sda",smart_id="241",serial_number="ZA25ZDR9"} 160168940160
smartmon_g_sense_error_rate_raw_value{disk="/dev/sda",smart_id="191",serial_number="ZA25ZDR9"} 15090
smartmon_spin_retry_count_value{disk="/dev/sda",smart_id="10",serial_number="ZA25ZDR9"} 100
smartmon_logical_block_size_bytes{disk="/dev/sda"} 512
smartmon_power_cycle_count_value{disk="/dev/sda",smart_id="12",serial_number="ZA25ZDR9"} 100
smartmon_raw_read_error_rate_value{disk="/dev/sda",smart_id="1",serial_number="ZA25ZDR9"} 83
smartmon_temperature_current_celsius{disk="/dev/sda"} 25
smartmon_hardware_ecc_recovered_raw_string_value{disk="/dev/sda",smart_id="195",serial_number="ZA25ZDR9"} 204595109
smartmon_power_off_retract_count_raw_string_value{disk="/dev/sda",smart_id="192",serial_number="ZA25ZDR9"} 319
smartmon_g_sense_error_rate_value{disk="/dev/sda",smart_id="191",serial_number="ZA25ZDR9"} 93
smartmon_reallocated_sector_ct_raw_value{disk="/dev/sda",smart_id="5",serial_number="ZA25ZDR9"} 0
smartmon_head_flying_hours_value{disk="/dev/sda",smart_id="240",serial_number="ZA25ZDR9"} 100
smartmon_start_stop_count_raw_string_value{disk="/dev/sda",smart_id="4",serial_number="ZA25ZDR9"} 90
smartmon_head_flying_hours_raw_value{disk="/dev/sda",smart_id="240",serial_number="ZA25ZDR9"} 8032928873354209
smartmon_local_time_t{disk="/dev/sda"} 1761615905
smartmon_power_cycle_count_raw_value{disk="/dev/sda",smart_id="12",serial_number="ZA25ZDR9"} 90
smartmon_power_off_retract_count_raw_value{disk="/dev/sda",smart_id="192",serial_number="ZA25ZDR9"} 319
smartmon_power_on_hours_value{disk="/dev/sda",smart_id="9",serial_number="ZA25ZDR9"} 56
smartmon_reported_uncorrect_raw_string_value{disk="/dev/sda",smart_id="187",serial_number="ZA25ZDR9"} 0
smartmon_user_capacity_blocks{disk="/dev/sda"} 19532873728
smartmon_hardware_ecc_recovered_raw_value{disk="/dev/sda",smart_id="195",serial_number="ZA25ZDR9"} 204595109
smartmon_current_pending_sector_raw_string_value{disk="/dev/sda",smart_id="197",serial_number="ZA25ZDR9"} 0
smartmon_scrape_success{disk="/dev/sda"} 1
smartmon_head_flying_hours_raw_string_value{disk="/dev/sda",smart_id="240",serial_number="ZA25ZDR9"} 37857
smartmon_udma_crc_error_count_raw_string_value{disk="/dev/sda",smart_id="199",serial_number="ZA25ZDR9"} 0
smartmon_offline_uncorrectable_raw_string_value{disk="/dev/sda",smart_id="198",serial_number="ZA25ZDR9"} 0
smartmon_spin_up_time_value{disk="/dev/sda",smart_id="3",serial_number="ZA25ZDR9"} 91
smartmon_seek_error_rate_raw_value{disk="/dev/sda",smart_id="7",serial_number="ZA25ZDR9"} 4135089746
smartmon_total_lbas_written_value{disk="/dev/sda",smart_id="241",serial_number="ZA25ZDR9"} 100
smartmon_load_cycle_count_raw_value{disk="/dev/sda",smart_id="193",serial_number="ZA25ZDR9"} 1762
smartmon_total_lbas_written_raw_value{disk="/dev/sda",smart_id="241",serial_number="ZA25ZDR9"} 160168940160
smartmon_total_lbas_read_raw_value{disk="/dev/sda",smart_id="242",serial_number="ZA25ZDR9"} 1103051083813
smartmon_power_on_hours{disk="/dev/sda"} 38686
smartmon_temperature_celsius_raw_string_value{disk="/dev/sda",smart_id="194",serial_number="ZA25ZDR9"} 25
smartmon_load_cycle_count_raw_string_value{disk="/dev/sda",smart_id="193",serial_number="ZA25ZDR9"} 1762
smartmon_start_stop_count_value{disk="/dev/sda",smart_id="4",serial_number="ZA25ZDR9"} 100
smartmon_raw_read_error_rate_raw_value{disk="/dev/sda",smart_id="1",serial_number="ZA25ZDR9"} 204595109
smartmon_total_lbas_read_raw_string_value{disk="/dev/sda",smart_id="242",serial_number="ZA25ZDR9"} 1103051083813
smartmon_current_pending_sector_raw_value{disk="/dev/sda",smart_id="197",serial_number="ZA25ZDR9"} 0
smartmon_info{disk="/dev/sda",device_type="hdd",serial_number="ZA25ZDR9",model_name="ST10000NM0016-1TT101"} 1
smartmon_reallocated_sector_ct_raw_string_value{disk="/dev/sda",smart_id="5",serial_number="ZA25ZDR9"} 0
smartmon_hardware_ecc_recovered_value{disk="/dev/sda",smart_id="195",serial_number="ZA25ZDR9"} 32
smartmon_g_sense_error_rate_raw_string_value{disk="/dev/sda",smart_id="191",serial_number="ZA25ZDR9"} 15090
smartmon_load_cycle_count_value{disk="/dev/sda",smart_id="193",serial_number="ZA25ZDR9"} 100
smartmon_command_timeout_raw_value{disk="/dev/sda",smart_id="188",serial_number="ZA25ZDR9"} 4295032833
smartmon_high_fly_writes_raw_string_value{disk="/dev/sda",smart_id="189",serial_number="ZA25ZDR9"} 13
smartmon_smart_status_passed{disk="/dev/sda"} 1
smartmon_collector_version{version="0.0.1"} 1
smartmon_spin_up_time_raw_string_value{disk="/dev/sda",smart_id="3",serial_number="ZA25ZDR9"} 0
smartmon_user_capacity_bytes{disk="/dev/sda"} 10000831348736
smartmon_power_on_hours_raw_value{disk="/dev/sda",smart_id="9",serial_number="ZA25ZDR9"} 144332376020766
smartmon_command_timeout_raw_string_value{disk="/dev/sda",smart_id="188",serial_number="ZA25ZDR9"} 1
smartmon_spin_up_time_raw_value{disk="/dev/sda",smart_id="3",serial_number="ZA25ZDR9"} 0
smartmon_airflow_temperature_cel_raw_string_value{disk="/dev/sda",smart_id="190",serial_number="ZA25ZDR9"} 25
smartmon_end_to_end_error_raw_value{disk="/dev/sda",smart_id="184",serial_number="ZA25ZDR9"} 0
smartmon_command_timeout_value{disk="/dev/sda",smart_id="188",serial_number="ZA25ZDR9"} 100
smartmon_offline_uncorrectable_raw_value{disk="/dev/sda",smart_id="198",serial_number="ZA25ZDR9"} 0
smartmon_reported_uncorrect_value{disk="/dev/sda",smart_id="187",serial_number="ZA25ZDR9"} 100
smartmon_seek_error_rate_value{disk="/dev/sda",smart_id="7",serial_number="ZA25ZDR9"} 96
smartmon_power_on_hours_raw_string_value{disk="/dev/sda",smart_id="9",serial_number="ZA25ZDR9"} 38686
smartmon_airflow_temperature_cel_raw_value{disk="/dev/sda",smart_id="190",serial_number="ZA25ZDR9"} 421068825
smartmon_seek_error_rate_raw_string_value{disk="/dev/sda",smart_id="7",serial_number="ZA25ZDR9"} 4135089746
smartmon_reported_uncorrect_raw_value{disk="/dev/sda",smart_id="187",serial_number="ZA25ZDR9"} 0
smartmon_udma_crc_error_count_raw_value{disk="/dev/sda",smart_id="199",serial_number="ZA25ZDR9"} 0
smartmon_start_stop_count_raw_value{disk="/dev/sda",smart_id="4",serial_number="ZA25ZDR9"} 90
smartmon_current_pending_sector_value{disk="/dev/sda",smart_id="197",serial_number="ZA25ZDR9"} 100
smartmon_end_to_end_error_value{disk="/dev/sda",smart_id="184",serial_number="ZA25ZDR9"} 100
smartmon_power_cycle_count_raw_string_value{disk="/dev/sda",smart_id="12",serial_number="ZA25ZDR9"} 90
smartmon_offline_uncorrectable_value{disk="/dev/sda",smart_id="198",serial_number="ZA25ZDR9"} 100
smartmon_udma_crc_error_count_value{disk="/dev/sda",smart_id="199",serial_number="ZA25ZDR9"} 200
smartmon_smartctl_version{version="7.5"} 1
smartmon_power_off_retract_count_value{disk="/dev/sda",smart_id="192",serial_number="ZA25ZDR9"} 100
smartmon_power_cycle_count{disk="/dev/sda"} 90
smartmon_high_fly_writes_value{disk="/dev/sda",smart_id="189",serial_number="ZA25ZDR9"} 87
smartmon_physical_block_size_bytes{disk="/dev/sda"} 4096
smartmon_temperature_celsius_value{disk="/dev/sda",smart_id="194",serial_number="ZA25ZDR9"} 25
""".strip()


@pytest.fixture
def smartctl_hdd_data2():
    return {
        "json_format_version": [1, 0],
        "smartctl": {
            "version": [7, 5],
            "pre_release": False,
            "svn_revision": "5714",
            "platform_info": "x86_64-linux-6.16.10-arch1-1",
            "build_info": "(local build)",
            "argv": ["smartctl", "--json", "--all", "/dev/sdb"],
            "drive_database_version": {"string": "7.5/5706"},
            "exit_status": 0,
        },
        "local_time": {"time_t": 1761615905, "asctime": "Tue Oct 28 04:45:05 2025 MSK"},
        "device": {
            "name": "/dev/sdb",
            "info_name": "/dev/sdb [SAT]",
            "type": "sat",
            "protocol": "ATA",
        },
        "model_family": "Seagate Enterprise Capacity 3.5 HDD",
        "model_name": "ST10000NM0016-1TT101",
        "serial_number": "ZA25ZDR9",
        "wwn": {"naa": 5, "oui": 3152, "id": 2962325376},
        "firmware_version": "SND0",
        "user_capacity": {"blocks": 19532873728, "bytes": 10000831348736},
        "logical_block_size": 512,
        "physical_block_size": 4096,
        "rotation_rate": 7200,
        "form_factor": {"ata_value": 2, "name": "3.5 inches"},
        "trim": {"supported": False},
        "in_smartctl_database": True,
        "ata_version": {
            "string": "ACS-3 T13/2161-D revision 5",
            "major_value": 2032,
            "minor_value": 109,
        },
        "sata_version": {"string": "SATA 3.1", "value": 127},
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
                "status": {
                    "value": 130,
                    "string": "was completed without error",
                    "passed": True,
                },
                "completion_seconds": 567,
            },
            "self_test": {
                "status": {
                    "value": 0,
                    "string": "completed without error",
                    "passed": True,
                },
                "polling_minutes": {"short": 1, "extended": 858, "conveyance": 2},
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
            "value": 20669,
            "error_recovery_control_supported": True,
            "feature_control_supported": True,
            "data_table_supported": True,
        },
        "ata_smart_attributes": {
            "revision": 10,
            "table": [
                {
                    "id": 1,
                    "name": "Raw_Read_Error_Rate",
                    "value": 83,
                    "worst": 64,
                    "thresh": 44,
                    "when_failed": "",
                    "flags": {
                        "value": 15,
                        "string": "POSR-- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 204595109, "string": "204595109"},
                },
                {
                    "id": 3,
                    "name": "Spin_Up_Time",
                    "value": 91,
                    "worst": 91,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 3,
                        "string": "PO---- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 4,
                    "name": "Start_Stop_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 20,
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
                    "raw": {"value": 90, "string": "90"},
                },
                {
                    "id": 5,
                    "name": "Reallocated_Sector_Ct",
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
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 7,
                    "name": "Seek_Error_Rate",
                    "value": 96,
                    "worst": 60,
                    "thresh": 45,
                    "when_failed": "",
                    "flags": {
                        "value": 15,
                        "string": "POSR-- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 4135089746, "string": "4135089746"},
                },
                {
                    "id": 9,
                    "name": "Power_On_Hours",
                    "value": 56,
                    "worst": 56,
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
                    "raw": {"value": 144332376020766, "string": "38686 (131 69 0)"},
                },
                {
                    "id": 10,
                    "name": "Spin_Retry_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 97,
                    "when_failed": "",
                    "flags": {
                        "value": 19,
                        "string": "PO--C- ",
                        "prefailure": True,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": False,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 12,
                    "name": "Power_Cycle_Count",
                    "value": 100,
                    "worst": 100,
                    "thresh": 20,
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
                    "raw": {"value": 90, "string": "90"},
                },
                {
                    "id": 184,
                    "name": "End-to-End_Error",
                    "value": 100,
                    "worst": 100,
                    "thresh": 99,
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
                    "raw": {"value": 4295032833, "string": "1 1 1"},
                },
                {
                    "id": 189,
                    "name": "High_Fly_Writes",
                    "value": 87,
                    "worst": 87,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 58,
                        "string": "-O-RCK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": True,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 13, "string": "13"},
                },
                {
                    "id": 190,
                    "name": "Airflow_Temperature_Cel",
                    "value": 75,
                    "worst": 62,
                    "thresh": 40,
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
                    "raw": {"value": 421068825, "string": "25 (Min/Max 25/25)"},
                },
                {
                    "id": 191,
                    "name": "G-Sense_Error_Rate",
                    "value": 93,
                    "worst": 93,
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
                    "raw": {"value": 15090, "string": "15090"},
                },
                {
                    "id": 192,
                    "name": "Power-Off_Retract_Count",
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
                    "raw": {"value": 319, "string": "319"},
                },
                {
                    "id": 193,
                    "name": "Load_Cycle_Count",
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
                    "raw": {"value": 1762, "string": "1762"},
                },
                {
                    "id": 194,
                    "name": "Temperature_Celsius",
                    "value": 25,
                    "worst": 40,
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
                    "raw": {"value": 47244640281, "string": "25 (0 11 0 0 0)"},
                },
                {
                    "id": 195,
                    "name": "Hardware_ECC_Recovered",
                    "value": 32,
                    "worst": 1,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 26,
                        "string": "-O-RC- ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": True,
                        "event_count": True,
                        "auto_keep": False,
                    },
                    "raw": {"value": 204595109, "string": "204595109"},
                },
                {
                    "id": 197,
                    "name": "Current_Pending_Sector",
                    "value": 100,
                    "worst": 100,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 18,
                        "string": "-O--C- ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": False,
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
                        "value": 16,
                        "string": "----C- ",
                        "prefailure": False,
                        "updated_online": False,
                        "performance": False,
                        "error_rate": False,
                        "event_count": True,
                        "auto_keep": False,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 199,
                    "name": "UDMA_CRC_Error_Count",
                    "value": 200,
                    "worst": 200,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 62,
                        "string": "-OSRCK ",
                        "prefailure": False,
                        "updated_online": True,
                        "performance": True,
                        "error_rate": True,
                        "event_count": True,
                        "auto_keep": True,
                    },
                    "raw": {"value": 0, "string": "0"},
                },
                {
                    "id": 240,
                    "name": "Head_Flying_Hours",
                    "value": 100,
                    "worst": 253,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 0,
                        "string": "------ ",
                        "prefailure": False,
                        "updated_online": False,
                        "performance": False,
                        "error_rate": False,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 8032928873354209, "string": "37857h+31m+10.312s"},
                },
                {
                    "id": 241,
                    "name": "Total_LBAs_Written",
                    "value": 100,
                    "worst": 253,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 0,
                        "string": "------ ",
                        "prefailure": False,
                        "updated_online": False,
                        "performance": False,
                        "error_rate": False,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 160168940160, "string": "160168940160"},
                },
                {
                    "id": 242,
                    "name": "Total_LBAs_Read",
                    "value": 100,
                    "worst": 253,
                    "thresh": 0,
                    "when_failed": "",
                    "flags": {
                        "value": 0,
                        "string": "------ ",
                        "prefailure": False,
                        "updated_online": False,
                        "performance": False,
                        "error_rate": False,
                        "event_count": False,
                        "auto_keep": False,
                    },
                    "raw": {"value": 1103051083813, "string": "1103051083813"},
                },
            ],
        },
        "spare_available": {"current_percent": 100, "threshold_percent": 10},
        "power_on_time": {"hours": 38686},
        "power_cycle_count": 90,
        "temperature": {"current": 25},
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
