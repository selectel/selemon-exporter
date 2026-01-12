import pytest


@pytest.fixture
def expected_smartctl_ssd():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_collector_version gauge
# TYPE smartmon_smartctl_version gauge
smartmon_bad_blk_ct_lat_erl_raw_string_value{disk="/dev/sda",smart_id="169",serial_number="201527B30B75"} 0
smartmon_bad_blk_ct_lat_erl_raw_value{disk="/dev/sda",smart_id="169",serial_number="201527B30B75"} 0
smartmon_bad_blk_ct_lat_erl_value{disk="/dev/sda",smart_id="169",serial_number="201527B30B75"} 100
smartmon_avg_block_erase_count_raw_string_value{disk="/dev/sda",smart_id="173",serial_number="201527B30B75"} 344
smartmon_avg_block_erase_count_raw_value{disk="/dev/sda",smart_id="173",serial_number="201527B30B75"} 344
smartmon_avg_block_erase_count_value{disk="/dev/sda",smart_id="173",serial_number="201527B30B75"} 95
smartmon_bckgnd_program_page_cnt_raw_string_value{disk="/dev/sda",smart_id="248",serial_number="201527B30B75"} 15362505983
smartmon_bckgnd_program_page_cnt_raw_value{disk="/dev/sda",smart_id="248",serial_number="201527B30B75"} 15362505983
smartmon_bckgnd_program_page_cnt_value{disk="/dev/sda",smart_id="248",serial_number="201527B30B75"} 100
smartmon_collector_version{version="0.0.1"} 1
smartmon_command_timeout_raw_string_value{disk="/dev/sda",smart_id="188",serial_number="201527B30B75"} 71
smartmon_command_timeout_raw_value{disk="/dev/sda",smart_id="188",serial_number="201527B30B75"} 71
smartmon_command_timeout_value{disk="/dev/sda",smart_id="188",serial_number="201527B30B75"} 100
smartmon_current_pending_sector_raw_string_value{disk="/dev/sda",smart_id="197",serial_number="201527B30B75"} 0
smartmon_current_pending_sector_raw_value{disk="/dev/sda",smart_id="197",serial_number="201527B30B75"} 0
smartmon_current_pending_sector_value{disk="/dev/sda",smart_id="197",serial_number="201527B30B75"} 100
smartmon_end_to_end_error_raw_string_value{disk="/dev/sda",smart_id="184",serial_number="201527B30B75"} 0
smartmon_end_to_end_error_raw_value{disk="/dev/sda",smart_id="184",serial_number="201527B30B75"} 0
smartmon_end_to_end_error_value{disk="/dev/sda",smart_id="184",serial_number="201527B30B75"} 100
smartmon_erase_fail_count_raw_string_value{disk="/dev/sda",smart_id="172",serial_number="201527B30B75"} 0
smartmon_erase_fail_count_raw_value{disk="/dev/sda",smart_id="172",serial_number="201527B30B75"} 0
smartmon_erase_fail_count_value{disk="/dev/sda",smart_id="172",serial_number="201527B30B75"} 100
smartmon_hardware_ecc_recovered_raw_string_value{disk="/dev/sda",smart_id="195",serial_number="201527B30B75"} 0
smartmon_hardware_ecc_recovered_raw_value{disk="/dev/sda",smart_id="195",serial_number="201527B30B75"} 0
smartmon_hardware_ecc_recovered_value{disk="/dev/sda",smart_id="195",serial_number="201527B30B75"} 100
smartmon_host_program_page_count_raw_string_value{disk="/dev/sda",smart_id="247",serial_number="201527B30B75"} 12853495812
smartmon_host_program_page_count_raw_value{disk="/dev/sda",smart_id="247",serial_number="201527B30B75"} 12853495812
smartmon_host_program_page_count_value{disk="/dev/sda",smart_id="247",serial_number="201527B30B75"} 100
smartmon_info{disk="/dev/sda",device_type="ssd",serial_number="201527B30B75",model_name="Micron_5300_MTFDDAK960TDS"} 1
smartmon_integ_scan_complete_cnt_raw_string_value{disk="/dev/sda",smart_id="211",serial_number="201527B30B75"} 208
smartmon_integ_scan_complete_cnt_raw_value{disk="/dev/sda",smart_id="211",serial_number="201527B30B75"} 208
smartmon_integ_scan_complete_cnt_value{disk="/dev/sda",smart_id="211",serial_number="201527B30B75"} 100
smartmon_integ_scan_folding_cnt_raw_string_value{disk="/dev/sda",smart_id="212",serial_number="201527B30B75"} 1
smartmon_integ_scan_folding_cnt_raw_value{disk="/dev/sda",smart_id="212",serial_number="201527B30B75"} 1
smartmon_integ_scan_folding_cnt_value{disk="/dev/sda",smart_id="212",serial_number="201527B30B75"} 100
smartmon_local_time_t{disk="/dev/sda"} 1761601630
smartmon_logical_block_size_bytes{disk="/dev/sda"} 512
smartmon_offline_uncorrectable_raw_string_value{disk="/dev/sda",smart_id="198",serial_number="201527B30B75"} 0
smartmon_offline_uncorrectable_raw_value{disk="/dev/sda",smart_id="198",serial_number="201527B30B75"} 0
smartmon_offline_uncorrectable_value{disk="/dev/sda",smart_id="198",serial_number="201527B30B75"} 100
smartmon_percent_lifetime_remain_raw_string_value{disk="/dev/sda",smart_id="202",serial_number="201527B30B75"} 5
smartmon_percent_lifetime_remain_raw_value{disk="/dev/sda",smart_id="202",serial_number="201527B30B75"} 5
smartmon_percent_lifetime_remain_value{disk="/dev/sda",smart_id="202",serial_number="201527B30B75"} 95
smartmon_physical_block_size_bytes{disk="/dev/sda"} 4096
smartmon_power_cycle_count_raw_string_value{disk="/dev/sda",smart_id="12",serial_number="201527B30B75"} 74
smartmon_power_cycle_count_raw_value{disk="/dev/sda",smart_id="12",serial_number="201527B30B75"} 74
smartmon_power_cycle_count_value{disk="/dev/sda",smart_id="12",serial_number="201527B30B75"} 100
smartmon_power_cycle_count{disk="/dev/sda"} 74
smartmon_power_on_hours_raw_string_value{disk="/dev/sda",smart_id="9",serial_number="201527B30B75"} 23704
smartmon_power_on_hours_raw_value{disk="/dev/sda",smart_id="9",serial_number="201527B30B75"} 23704
smartmon_power_on_hours_value{disk="/dev/sda",smart_id="9",serial_number="201527B30B75"} 100
smartmon_power_on_hours{disk="/dev/sda"} 23704
smartmon_program_fail_count_raw_string_value{disk="/dev/sda",smart_id="171",serial_number="201527B30B75"} 2
smartmon_program_fail_count_raw_value{disk="/dev/sda",smart_id="171",serial_number="201527B30B75"} 2
smartmon_program_fail_count_value{disk="/dev/sda",smart_id="171",serial_number="201527B30B75"} 100
smartmon_rain_success_recovered_raw_string_value{disk="/dev/sda",smart_id="210",serial_number="201527B30B75"} 24
smartmon_rain_success_recovered_raw_value{disk="/dev/sda",smart_id="210",serial_number="201527B30B75"} 24
smartmon_rain_success_recovered_value{disk="/dev/sda",smart_id="210",serial_number="201527B30B75"} 100
smartmon_raw_read_error_rate_raw_string_value{disk="/dev/sda",smart_id="1",serial_number="201527B30B75"} 0
smartmon_raw_read_error_rate_raw_value{disk="/dev/sda",smart_id="1",serial_number="201527B30B75"} 0
smartmon_raw_read_error_rate_value{disk="/dev/sda",smart_id="1",serial_number="201527B30B75"} 100
smartmon_reallocated_event_count_raw_string_value{disk="/dev/sda",smart_id="196",serial_number="201527B30B75"} 1
smartmon_reallocated_event_count_raw_value{disk="/dev/sda",smart_id="196",serial_number="201527B30B75"} 1
smartmon_reallocated_event_count_value{disk="/dev/sda",smart_id="196",serial_number="201527B30B75"} 100
smartmon_reallocated_sector_ct_raw_string_value{disk="/dev/sda",smart_id="5",serial_number="201527B30B75"} 1
smartmon_reallocated_sector_ct_raw_value{disk="/dev/sda",smart_id="5",serial_number="201527B30B75"} 1
smartmon_reallocated_sector_ct_value{disk="/dev/sda",smart_id="5",serial_number="201527B30B75"} 100
smartmon_reported_uncorrect_raw_string_value{disk="/dev/sda",smart_id="187",serial_number="201527B30B75"} 0
smartmon_reported_uncorrect_raw_value{disk="/dev/sda",smart_id="187",serial_number="201527B30B75"} 0
smartmon_reported_uncorrect_value{disk="/dev/sda",smart_id="187",serial_number="201527B30B75"} 100
smartmon_reserved_block_pct_raw_string_value{disk="/dev/sda",smart_id="170",serial_number="201527B30B75"} 1
smartmon_reserved_block_pct_raw_value{disk="/dev/sda",smart_id="170",serial_number="201527B30B75"} 1
smartmon_reserved_block_pct_value{disk="/dev/sda",smart_id="170",serial_number="201527B30B75"} 100
smartmon_sata_int_downshift_ct_raw_string_value{disk="/dev/sda",smart_id="183",serial_number="201527B30B75"} 0
smartmon_sata_int_downshift_ct_raw_value{disk="/dev/sda",smart_id="183",serial_number="201527B30B75"} 0
smartmon_sata_int_downshift_ct_value{disk="/dev/sda",smart_id="183",serial_number="201527B30B75"} 100
smartmon_scrape_success{disk="/dev/sda"} 1
smartmon_smart_status_passed{disk="/dev/sda"} 1
smartmon_smartctl_version{version="7.4"} 1
smartmon_temperature_celsius_raw_string_value{disk="/dev/sda",smart_id="194",serial_number="201527B30B75"} 24
smartmon_temperature_celsius_raw_value{disk="/dev/sda",smart_id="194",serial_number="201527B30B75"} 167504445464
smartmon_temperature_celsius_value{disk="/dev/sda",smart_id="194",serial_number="201527B30B75"} 76
smartmon_temperature_current_celsius{disk="/dev/sda"} 24
smartmon_total_lbas_written_raw_string_value{disk="/dev/sda",smart_id="246",serial_number="201527B30B75"} 411311485092
smartmon_total_lbas_written_raw_value{disk="/dev/sda",smart_id="246",serial_number="201527B30B75"} 411311485092
smartmon_total_lbas_written_value{disk="/dev/sda",smart_id="246",serial_number="201527B30B75"} 100
smartmon_udma_crc_error_count_raw_string_value{disk="/dev/sda",smart_id="199",serial_number="201527B30B75"} 0
smartmon_udma_crc_error_count_raw_value{disk="/dev/sda",smart_id="199",serial_number="201527B30B75"} 0
smartmon_udma_crc_error_count_value{disk="/dev/sda",smart_id="199",serial_number="201527B30B75"} 100
smartmon_unexpect_power_loss_ct_raw_string_value{disk="/dev/sda",smart_id="174",serial_number="201527B30B75"} 11
smartmon_unexpect_power_loss_ct_raw_value{disk="/dev/sda",smart_id="174",serial_number="201527B30B75"} 11
smartmon_unexpect_power_loss_ct_value{disk="/dev/sda",smart_id="174",serial_number="201527B30B75"} 100
smartmon_unused_rsvd_blk_cnt_tot_raw_string_value{disk="/dev/sda",smart_id="180",serial_number="201527B30B75"} 2982
smartmon_unused_rsvd_blk_cnt_tot_raw_value{disk="/dev/sda",smart_id="180",serial_number="201527B30B75"} 2982
smartmon_unused_rsvd_blk_cnt_tot_value{disk="/dev/sda",smart_id="180",serial_number="201527B30B75"} 100
smartmon_user_capacity_blocks{disk="/dev/sda"} 1875385008
smartmon_user_capacity_bytes{disk="/dev/sda"} 960197124096
smartmon_write_error_rate_raw_string_value{disk="/dev/sda",smart_id="206",serial_number="201527B30B75"} 2
smartmon_write_error_rate_raw_value{disk="/dev/sda",smart_id="206",serial_number="201527B30B75"} 2
smartmon_write_error_rate_value{disk="/dev/sda",smart_id="206",serial_number="201527B30B75"} 100
""".strip()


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
                "/dev/sda",
            ],
            "drive_database_version": {"string": "7.3/5528"},
            "exit_status": 0,
        },
        "local_time": {"time_t": 1761601630, "asctime": "Tue Oct 28 00:47:10 2025 MSK"},
        "device": {
            "name": "/dev/sda",
            "info_name": "/dev/sda [SAT]",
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
                    "id": 169,
                    "name": "Bad_Blk_Ct_Lat/Erl",
                    "value": 100,
                    "worst": 100,
                    "thresh": 10,
                    "when_failed": "",
                    "flags": {
                    "value": 0,
                    "string": "------ ",
                    "prefailure": False,
                    "updated_online": False,
                    "performance": False,
                    "error_rate": False,
                    "event_count": False,
                    "auto_keep": False
                    },
                    "raw": {
                    "value": 0,
                    "string": "0/0"
                    }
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
def expected_smartctl_ssd2():
    return """
# HELP smartmon_collector_version Version of the mon_collector
# HELP smartmon_smartctl_version Version of smartctl utility
# TYPE smartmon_collector_version gauge
# TYPE smartmon_smartctl_version gauge
smartmon_total_lbas_read_value{disk="/dev/sda",smart_id="242",serial_number="22342P800103"} 253
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="170",serial_number="22342P800103"} 100
smartmon_power_cycle_count{disk="/dev/sda"} 78
smartmon_smart_status_passed{disk="/dev/sda"} 1
smartmon_total_lbas_written_value{disk="/dev/sda",smart_id="241",serial_number="22342P800103"} 253
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="167",serial_number="22342P800103"} 63
smartmon_unknown_ssd_attribute_raw_value{disk="/dev/sda",smart_id="230",serial_number="22342P800103"} 62983766030664
smartmon_power_on_hours{disk="/dev/sda"} 9396
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="244",serial_number="22342P800103"} 0
smartmon_command_timeout_raw_string_value{disk="/dev/sda",smart_id="188",serial_number="22342P800103"} 0
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="167",serial_number="22342P800103"} 100
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="172",serial_number="22342P800103"} 100
smartmon_power_on_hours_raw_value{disk="/dev/sda",smart_id="9",serial_number="22342P800103"} 9396
smartmon_udma_crc_error_count_raw_value{disk="/dev/sda",smart_id="199",serial_number="22342P800103"} 0
smartmon_command_timeout_value{disk="/dev/sda",smart_id="188",serial_number="22342P800103"} 100
smartmon_physical_block_size_bytes{disk="/dev/sda"} 512
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="173",serial_number="22342P800103"} 100
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="165",serial_number="22342P800103"} 100
smartmon_scrape_success{disk="/dev/sda"} 1
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="168",serial_number="22342P800103"} 721
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="169",serial_number="22342P800103"} 197
smartmon_reported_uncorrect_raw_value{disk="/dev/sda",smart_id="187",serial_number="22342P800103"} 0
smartmon_command_timeout_raw_value{disk="/dev/sda",smart_id="188",serial_number="22342P800103"} 0
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="173",serial_number="22342P800103"} 705
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="169",serial_number="22342P800103"} 197
smartmon_temperature_celsius_value{disk="/dev/sda",smart_id="194",serial_number="22342P800103"} 100
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="166",serial_number="22342P800103"} 695
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="172",serial_number="22342P800103"} 0
smartmon_user_capacity_bytes{disk="/dev/sda"} 480103981056
smartmon_end_to_end_error_value{disk="/dev/sda",smart_id="184",serial_number="22342P800103"} 100
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="174",serial_number="22342P800103"} 45
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="168",serial_number="22342P800103"} 100
smartmon_unknown_ssd_attribute_raw_string_value{disk="/dev/sda",smart_id="230",serial_number="22342P800103"} 62983766030664
smartmon_smartctl_version{version="7.5"} 1
smartmon_end_to_end_error_raw_value{disk="/dev/sda",smart_id="184",serial_number="22342P800103"} 0
smartmon_media_wearout_indicator_raw_value{disk="/dev/sda",smart_id="233",serial_number="22342P800103"} 7834
smartmon_reported_uncorrect_value{disk="/dev/sda",smart_id="187",serial_number="22342P800103"} 100
smartmon_reallocated_sector_ct_raw_string_value{disk="/dev/sda",smart_id="5",serial_number="22342P800103"} 64
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="171",serial_number="22342P800103"} 100
smartmon_media_wearout_indicator_raw_string_value{disk="/dev/sda",smart_id="233",serial_number="22342P800103"} 7834
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="234",serial_number="22342P800103"} 1233796
smartmon_total_lbas_written_raw_value{disk="/dev/sda",smart_id="241",serial_number="22342P800103"} 234071
smartmon_collector_version{version="0.0.1"} 1
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="165",serial_number="22342P800103"} 96973287742000
smartmon_unknown_ssd_attribute_value{disk="/dev/sda",smart_id="230",serial_number="22342P800103"} 100
smartmon_temperature_celsius_raw_value{disk="/dev/sda",smart_id="194",serial_number="22342P800103"} 197569282064
smartmon_udma_crc_error_count_value{disk="/dev/sda",smart_id="199",serial_number="22342P800103"} 100
smartmon_end_to_end_error_raw_string_value{disk="/dev/sda",smart_id="184",serial_number="22342P800103"} 0
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="172",serial_number="22342P800103"} 0
smartmon_total_lbas_written_raw_string_value{disk="/dev/sda",smart_id="241",serial_number="22342P800103"} 234071
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="244",serial_number="22342P800103"} 100
smartmon_logical_block_size_bytes{disk="/dev/sda"} 512
smartmon_power_cycle_count_raw_string_value{disk="/dev/sda",smart_id="12",serial_number="22342P800103"} 78
smartmon_info{disk="/dev/sda",device_type="ssd",serial_number="22342P800103",model_name="WD Green 2.5 480GB"} 1
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="165",serial_number="22342P800103"} 96973287742000
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="171",serial_number="22342P800103"} 0
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="171",serial_number="22342P800103"} 0
smartmon_media_wearout_indicator_value{disk="/dev/sda",smart_id="233",serial_number="22342P800103"} 100
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="168",serial_number="22342P800103"} 721
smartmon_available_reservd_space_value{disk="/dev/sda",smart_id="232",serial_number="22342P800103"} 100
smartmon_available_reservd_space_raw_string_value{disk="/dev/sda",smart_id="232",serial_number="22342P800103"} 70
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="166",serial_number="22342P800103"} 100
smartmon_udma_crc_error_count_raw_string_value{disk="/dev/sda",smart_id="199",serial_number="22342P800103"} 0
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="244",serial_number="22342P800103"} 0
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="174",serial_number="22342P800103"} 45
smartmon_user_capacity_blocks{disk="/dev/sda"} 937703088
smartmon_power_cycle_count_value{disk="/dev/sda",smart_id="12",serial_number="22342P800103"} 100
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="174",serial_number="22342P800103"} 100
smartmon_power_on_hours_raw_string_value{disk="/dev/sda",smart_id="9",serial_number="22342P800103"} 9396
smartmon_reallocated_sector_ct_value{disk="/dev/sda",smart_id="5",serial_number="22342P800103"} 100
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="170",serial_number="22342P800103"} 64
smartmon_reallocated_sector_ct_raw_value{disk="/dev/sda",smart_id="5",serial_number="22342P800103"} 64
smartmon_local_time_t{disk="/dev/sda"} 1761614620
smartmon_temperature_current_celsius{disk="/dev/sda"} 16
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="234",serial_number="22342P800103"} 100
smartmon_total_lbas_read_raw_string_value{disk="/dev/sda",smart_id="242",serial_number="22342P800103"} 254216
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="167",serial_number="22342P800103"} 63
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="234",serial_number="22342P800103"} 1233796
smartmon_unknown_attribute_value{disk="/dev/sda",smart_id="169",serial_number="22342P800103"} 100
smartmon_unknown_attribute_raw_string_value{disk="/dev/sda",smart_id="170",serial_number="22342P800103"} 64
smartmon_total_lbas_read_raw_value{disk="/dev/sda",smart_id="242",serial_number="22342P800103"} 254216
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="166",serial_number="22342P800103"} 695
smartmon_reported_uncorrect_raw_string_value{disk="/dev/sda",smart_id="187",serial_number="22342P800103"} 0
smartmon_available_reservd_space_raw_value{disk="/dev/sda",smart_id="232",serial_number="22342P800103"} 70
smartmon_power_on_hours_value{disk="/dev/sda",smart_id="9",serial_number="22342P800103"} 100
smartmon_power_cycle_count_raw_value{disk="/dev/sda",smart_id="12",serial_number="22342P800103"} 78
smartmon_unknown_attribute_raw_value{disk="/dev/sda",smart_id="173",serial_number="22342P800103"} 705
smartmon_temperature_celsius_raw_string_value{disk="/dev/sda",smart_id="194",serial_number="22342P800103"} 16
""".strip()


@pytest.fixture
def smartctl_ssd_data2():
    return {
        "json_format_version": [1, 0],
        "smartctl": {
            "version": [7, 5],
            "pre_release": False,
            "svn_revision": "5714",
            "platform_info": "x86_64-linux-6.16.10-arch1-1",
            "build_info": "(local build)",
            "argv": ["smartctl", "--all", "-json", "/dev/sda"],
            "drive_database_version": {"string": "7.5/5706"},
            "exit_status": 0,
        },
        "local_time": {"time_t": 1761614620, "asctime": "Tue Oct 28 04:23:40 2025 MSK"},
        "device": {
            "name": "/dev/sda",
            "info_name": "/dev/sda [SAT]",
            "type": "sat",
            "protocol": "ATA",
        },
        "model_name": "WD Green 2.5 480GB",
        "serial_number": "22342P800103",
        "wwn": {"naa": 5, "oui": 6980, "id": 37534832477},
        "firmware_version": "42051100",
        "user_capacity": {"blocks": 937703088, "bytes": 480103981056},
        "logical_block_size": 512,
        "physical_block_size": 512,
        "rotation_rate": 0,
        "form_factor": {"ata_value": 3, "name": "2.5 inches"},
        "trim": {"supported": True, "deterministic": True, "zeroed": False},
        "in_smartctl_database": False,
        "ata_version": {
            "string": "ACS-4, ACS-2 T13/2015-D revision 3",
            "major_value": 4080,
            "minor_value": 272,
        },
        "sata_version": {"string": "SATA 3.2", "value": 255},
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
                "completion_seconds": 0,
            },
            "self_test": {
                "status": {
                    "value": 0,
                    "string": "completed without error",
                    "passed": True,
                },
                "polling_minutes": {"short": 1, "extended": 10, "conveyance": 1},
            },
            "capabilities": {
                "values": [113, 3],
                "exec_offline_immediate_supported": True,
                "offline_is_aborted_upon_new_cmd": False,
                "offline_surface_scan_supported": False,
                "self_tests_supported": True,
                "conveyance_self_test_supported": True,
                "selective_self_test_supported": True,
                "attribute_autosave_enabled": True,
                "error_logging_supported": True,
                "gp_logging_supported": True,
            },
        },
        "ata_smart_attributes": {
            "revision": 0,
            "table": [
                {
                    "id": 5,
                    "name": "Reallocated_Sector_Ct",
                    "value": 100,
                    "worst": 100,
                    "thresh": 10,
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
                    "raw": {"value": 64, "string": "64"},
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
                    "raw": {"value": 9396, "string": "9396"},
                },
                {
                    "id": 12,
                    "name": "Power_Cycle_Count",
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
                    "raw": {"value": 78, "string": "78"},
                },
                {
                    "id": 165,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 96973287742000, "string": "96973287742000"},
                },
                {
                    "id": 166,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 695, "string": "695"},
                },
                {
                    "id": 167,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 63, "string": "63"},
                },
                {
                    "id": 168,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 721, "string": "721"},
                },
                {
                    "id": 169,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 197, "string": "197"},
                },
                {
                    "id": 170,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 64, "string": "64"},
                },
                {
                    "id": 171,
                    "name": "Unknown_Attribute",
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
                    "id": 172,
                    "name": "Unknown_Attribute",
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
                    "id": 173,
                    "name": "Unknown_Attribute",
                    "value": 100,
                    "worst": 100,
                    "thresh": 5,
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
                    "raw": {"value": 705, "string": "705"},
                },
                {
                    "id": 174,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 45, "string": "45"},
                },
                {
                    "id": 184,
                    "name": "End-to-End_Error",
                    "value": 100,
                    "worst": 100,
                    "thresh": 97,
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
                    "id": 194,
                    "name": "Temperature_Celsius",
                    "value": 100,
                    "worst": 100,
                    "thresh": 14,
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
                    "raw": {"value": 197569282064, "string": "16 (Min/Max 12/46)"},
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
                    "id": 230,
                    "name": "Unknown_SSD_Attribute",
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
                    "raw": {"value": 62983766030664, "string": "62983766030664"},
                },
                {
                    "id": 232,
                    "name": "Available_Reservd_Space",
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
                    "raw": {"value": 70, "string": "70"},
                },
                {
                    "id": 233,
                    "name": "Media_Wearout_Indicator",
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
                    "raw": {"value": 7834, "string": "7834"},
                },
                {
                    "id": 234,
                    "name": "Unknown_Attribute",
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
                    "raw": {"value": 1233796, "string": "1233796"},
                },
                {
                    "id": 241,
                    "name": "Total_LBAs_Written",
                    "value": 253,
                    "worst": 253,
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
                    "raw": {"value": 234071, "string": "234071"},
                },
                {
                    "id": 242,
                    "name": "Total_LBAs_Read",
                    "value": 253,
                    "worst": 253,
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
                    "raw": {"value": 254216, "string": "254216"},
                },
                {
                    "id": 244,
                    "name": "Unknown_Attribute",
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
            ],
        },
        "spare_available": {"current_percent": 100, "threshold_percent": 10},
        "power_on_time": {"hours": 9396},
        "power_cycle_count": 78,
        "temperature": {"current": 16},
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
