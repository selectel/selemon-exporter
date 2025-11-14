import logging
import re
from datetime import datetime, timezone
from typing import Dict, List, Optional

from mon_collector.collectors.base import BaseCollector
from mon_collector.utils.base import UtilException
from mon_collector.utils.dmesg import DmesgUtil

logger = logging.getLogger(__name__)

MCE_PATTERN = re.compile(r"(mce.*error|error.*mce)", re.IGNORECASE)
GPU_PATTERN = re.compile(r"NVRM:.*|Xid.*|nvidia-drm.*", re.IGNORECASE)
IO_PATTERN = re.compile(r"I/O error", re.IGNORECASE)
FAILED_PATTERN = re.compile(r"\bfailed\b", re.IGNORECASE)
BLK_PATTERN = re.compile(r"blk_update_request", re.IGNORECASE)

PATTERNS = {
    "mce": MCE_PATTERN,
    "gpu": GPU_PATTERN,
    "io": IO_PATTERN,
    "fail": FAILED_PATTERN,
    "blk": BLK_PATTERN,
}


class DmesgCollector(BaseCollector):
    def __init__(self, timeout: Optional[float] = None):
        super(DmesgCollector, self).__init__()
        self.dmesg_util = DmesgUtil(timeout)
        self.output_file = "/var/lib/node_exporter/textfile_collector/dmesg_errors.prom"

    def parse_dmesg_errors(self, lines: List[str]) -> Dict[str, int]:
        counts: Dict[str, int] = {key: 0 for key in PATTERNS.keys()}

        for line in lines:
            for key, pattern in PATTERNS.items():
                if pattern.search(line):
                    counts[key] += 1

        return counts

    def collect_metrics(self) -> str:
        messages = []
        try:
            messages = self.dmesg_util.read_dmesg()
        except UtilException as err:
            logger.error(f"DmesgCollector: failed to read dmesg - {err}")
            return ""

        counts = self.parse_dmesg_errors(messages)

        timestamp = int(datetime.now(timezone.utc).timestamp())

        lines = [
            "# HELP dmesg_last_scrape_timestamp_seconds Unix timestamp of the last dmesg collection",
            "# TYPE dmesg_last_scrape_timestamp_seconds gauge",
            f"dmesg_last_scrape_timestamp_seconds {timestamp}",
        ]

        if not counts:
            logger.info("DmesgCollector: no error patterns matched in dmesg output")

        for key, value in counts.items():
            lines.append(
                f"# HELP dmesg_{key}_errors_count Number of dmesg messages matching {key} errors"
            )
            lines.append(f"# TYPE dmesg_{key}_errors_count gauge")
            lines.append(f"dmesg_{key}_errors_count {value}")

        return "\n".join(lines) + "\n"
