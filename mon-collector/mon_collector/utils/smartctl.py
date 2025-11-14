import json
from typing import Dict, Optional

from mon_collector.utils.base import Util, UtilException


class SmartctlUtil(Util):
    _smartctl: str = "/usr/sbin/smartctl"

    def run_smartctl(self, devpath: str = None, driver: str = None) -> Optional[Dict]:
        if devpath is None:
            raise UtilException("Device path is required")

        cmd = f"{self._smartctl} --json --all"
        if driver:
            cmd += f" -d {driver}"
        cmd += f" -T permissive {devpath}"
        output = self.run_command(cmd)
        
        try:
            output = self.run_command(cmd)
        except UtilException as e:
            output = getattr(e, "output", None) or getattr(self, "last_out", None)
            if not output:
                raise

        try:
            return json.loads(output)
        except Exception as e:
            raise UtilException(f"Failed to parse smartctl JSON: {e}")

