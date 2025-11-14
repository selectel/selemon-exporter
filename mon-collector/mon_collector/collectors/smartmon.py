import json
import logging
import os
from typing import Optional

from mon_collector import __version__ as COLLECTOR_VERSION
from mon_collector.collectors.base import BaseCollector
from mon_collector.helpers import (
    extract_first_int,
    metric_line,
    safe_get,
    sanitize_metric_name,
)
from mon_collector.utils.base import UtilException
from mon_collector.utils.smartctl import SmartctlUtil

logger = logging.getLogger(__name__)

SYS_CLASS_BLOCK = "/sys/class/block"

ALLOWED_TRANSPORTS = {
    "nvme",
    "sas",
    "sata",
    "scsi",
    "unknown",
    "pci",
    "mmc",
    "nvme_scsi",
}
EXCLUDE_PREFIXES = ("loop", "ram", "dm-", "loop")


class BaseDiskCollector(BaseCollector):
    def __init__(self, dev, labels_base, data):
        self.dev = dev
        self.devpath = f"/dev/{dev}"
        self.labels_base = labels_base
        self.data = data


class NVMeCollector(BaseDiskCollector):
    def collect_metrics(self):
        metrics = []

        if not self.data:
            metrics.append(metric_line("smartmon_scrape_success", self.labels_base, 0))
            return metrics

        metrics.append(metric_line("smartmon_scrape_success", self.labels_base, 1))
        log = safe_get(self.data, "nvme_smart_health_information_log") or {}

        def flatten_metrics(key_prefix, labels, value):
            if isinstance(value, dict):
                for k, v in value.items():
                    flatten_metrics(f"{key_prefix}_{k}", labels, v)
            elif isinstance(value, (list, tuple)):
                for idx, v in enumerate(value):
                    flatten_metrics(f"{key_prefix}", {**labels, "id": idx}, v)
            elif value is not None:
                metrics.append(metric_line(f"smartmon_{key_prefix}", labels, value))

        for k, v in log.items():
            flatten_metrics(f"nvme_{k}", self.labels_base, v)

        return metrics


class SSDCollector(BaseDiskCollector):
    def collect_metrics(self):
        metrics = []
        if not self.data:
            metrics.append(metric_line("smartmon_scrape_success", self.labels_base, 0))
            return metrics

        metrics.append(metric_line("smartmon_scrape_success", self.labels_base, 1))

        attrs = safe_get(self.data, "ata_smart_attributes", "table") or []
        for attr in attrs:
            aid = attr.get("id")
            name = sanitize_metric_name((attr.get("name") or "unknown").lower())
            val = attr.get("value")
            raw = attr.get("raw", {})
            raw_val = raw.get("value")
            raw_str_num = extract_first_int(
                raw.get("string") if isinstance(raw, dict) else raw
            )

            labels = {
                **self.labels_base,
                "smart_id": str(aid) if aid else "",
                "serial_number": safe_get(self.data, "serial_number") or "",
            }

            if val is not None:
                metrics.append(metric_line(f"smartmon_{name}_value", labels, val))
            if raw_val is not None:
                metrics.append(
                    metric_line(f"smartmon_{name}_raw_value", labels, raw_val)
                )
            metrics.append(
                metric_line(f"smartmon_{name}_raw_string_value", labels, raw_str_num)
            )

        return metrics


class HDDCollector(SSDCollector):
    pass


class SmartmonCollector(BaseCollector):
    _skip_return_msg = {
        "Read Self-test Log failed: Invalid Field in Command",
        "Read 16 entries from Error Information Log failed: PRP Offset Invalid",
    }

    def __init__(self, timeout: Optional[float] = None):
        super(SmartmonCollector, self).__init__()
        self.smartctl_util = SmartctlUtil(timeout)
        self.output_file = "/var/lib/node_exporter/textfile_collector/smartmon.prom"

    def list_block_devices(self):
        devices = []
        for d in sorted(os.listdir(SYS_CLASS_BLOCK)):
            if any(d.startswith(p) for p in EXCLUDE_PREFIXES):
                continue
            if os.path.exists(os.path.join(SYS_CLASS_BLOCK, d, "partition")):
                continue
            if not os.path.exists(os.path.join(SYS_CLASS_BLOCK, d, "device")):
                continue
            devices.append(d)
        return devices

    @staticmethod
    def detect_device_type(data):
        model = (data.get("model_name") or "").lower()
        rotation = data.get("rotation_rate")
        dev_type = (data.get("device", {}).get("type") or "").lower()

        if "nvme" in dev_type or "nvme" in model:
            return "nvme"
        if "ssd" in model or (rotation == 0):
            return "ssd"
        if "hdd" in model or (rotation and rotation > 0):
            return "hdd"
        return "unknown"

    def collect_metrics(self):
        smartctl_version = "unknown"
        metrics = []

        for dev in self.list_block_devices():
            labels_base = {"disk": f"/dev/{dev}"}
            data = None
            try:
                data = self.smartctl_util.run_smartctl(labels_base["disk"])
            except UtilException as err:
                logger.info(f"[smartctl][{labels_base['disk']}] Exit code - {self.smartctl_util.last_exit_code}. Warning: {err}")
                try:
                    data = json.loads(self.smartctl_util.last_out)
                except Exception:
                    logger.info(f"[{labels_base['disk']}] Failed to parse smartctl JSON: {self.smartctl_util.last_out }")
                    continue

            if data is None:
                logger.info(f"Could not read SMART for {dev}")
                continue

            version = safe_get(data, "smartctl", "version")
            if version and smartctl_version == "unknown":
                smartctl_version = ".".join(map(str, version))

            device_type = self.detect_device_type(data)

            model_name = safe_get(data, "model_name")

            if not model_name:
                model_name = safe_get(data, "scsi_model_name")

            info_labels = {
                **labels_base,
                "device_type": device_type,
                "serial_number": safe_get(data, "serial_number") or "",
                "model_name": model_name or "",
            }

            metrics.append(metric_line("smartmon_info", info_labels, 1))

            logical_block_size = safe_get(data, "logical_block_size")
            physical_block_size = safe_get(data, "physical_block_size")
            user_bytes = safe_get(data, "user_capacity", "bytes")
            user_blocks = safe_get(data, "user_capacity", "blocks")
            local_time = safe_get(data, "local_time", "time_t")

            if isinstance(logical_block_size, int):
                metrics.append(
                    metric_line(
                        "smartmon_logical_block_size_bytes",
                        labels_base,
                        logical_block_size,
                    )
                )
            if isinstance(physical_block_size, int):
                metrics.append(
                    metric_line(
                        "smartmon_physical_block_size_bytes",
                        labels_base,
                        physical_block_size,
                    )
                )
            if isinstance(user_bytes, int):
                metrics.append(
                    metric_line("smartmon_user_capacity_bytes", labels_base, user_bytes)
                )
            if isinstance(user_blocks, int):
                metrics.append(
                    metric_line(
                        "smartmon_user_capacity_blocks", labels_base, user_blocks
                    )
                )
            if isinstance(local_time, int):
                metrics.append(
                    metric_line("smartmon_local_time_t", labels_base, local_time)
                )

            smart_passed = safe_get(data, "smart_status", "passed")
            if isinstance(smart_passed, bool):
                metrics.append(
                    metric_line(
                        "smartmon_smart_status_passed",
                        labels_base,
                        1 if smart_passed else 0,
                    )
                )

            pot = safe_get(data, "power_on_time", "hours")
            if isinstance(pot, int):
                metrics.append(metric_line("smartmon_power_on_hours", labels_base, pot))

            pcc = safe_get(data, "power_cycle_count")
            if isinstance(pcc, int):
                metrics.append(
                    metric_line("smartmon_power_cycle_count", labels_base, pcc)
                )

            temp_cur = safe_get(data, "temperature", "current")
            if isinstance(temp_cur, int):
                metrics.append(
                    metric_line(
                        "smartmon_temperature_current_celsius", labels_base, temp_cur
                    )
                )

            if device_type == "nvme":
                collector = NVMeCollector(dev, labels_base, data)
            elif device_type == "ssd":
                collector = SSDCollector(dev, labels_base, data)
            elif device_type == "hdd":
                collector = HDDCollector(dev, labels_base, data)
            else:
                continue

            metrics.extend(collector.collect_metrics())

        header = [
            "# HELP smartmon_collector_version Version of the mon_collector",
            "# TYPE smartmon_collector_version gauge",
            f'smartmon_collector_version{{version="{COLLECTOR_VERSION}"}} 1',
            "# HELP smartmon_smartctl_version Version of smartctl utility",
            "# TYPE smartmon_smartctl_version gauge",
            f'smartmon_smartctl_version{{version="{smartctl_version}"}} 1',
        ]

        return "\n".join(header + metrics) + "\n"
