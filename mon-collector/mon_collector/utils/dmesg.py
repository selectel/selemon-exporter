from typing import List

from mon_collector.utils.base import Util


class DmesgUtil(Util):
    _dmesg: str = "/bin/dmesg"

    def read_dmesg(self) -> List:
        output = self.run_command(f"{self._dmesg} -T")
        return output.splitlines() if output else []
