import logging
import subprocess
from typing import Optional

logger = logging.getLogger(__name__)


class UtilException(Exception):
    pass


class Util:
    def __init__(self, timeout: Optional[float] = None):
        self._last_out: Optional[bytes] = None
        self._last_err: Optional[bytes] = None
        self._last_exit_code: Optional[int] = None
        self.timeout: Optional[float] = timeout

    @property
    def last_out(self) -> Optional[bytes]:
        return self._last_out

    @property
    def last_err(self) -> Optional[bytes]:
        return self._last_err

    @property
    def last_exit_code(self) -> Optional[int]:
        return self._last_exit_code

    def run_command(self, cmd: str) -> Optional[str]:
        if not self.timeout:
            self.timeout = 30
        try:
            logger.debug("Command: {cmd}".format(cmd=cmd))
            result = subprocess.run(
                cmd,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=self.timeout,
                check=False,
            )
            self._last_out = result.stdout
            self._last_err = result.stderr
            self._last_exit_code = result.returncode
            if self._last_exit_code:
                msg_error = f"Return code of '{cmd}' - {self._last_exit_code}."
                if self._last_err:
                    msg_error += f" Error: {self._last_err}"
                raise UtilException(msg_error)
            return self._last_out
        except subprocess.CalledProcessError as e:
            raise UtilException(
                f"Return code of '{cmd}' - {self._last_exit_code}. Error: {e}"
            )
        except subprocess.TimeoutExpired:
            raise UtilException(
                f"Command '{cmd}' timed out after {self.timeout} seconds."
            )