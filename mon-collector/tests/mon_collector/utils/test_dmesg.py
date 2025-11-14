import pytest

from mon_collector.utils.base import UtilException
from mon_collector.utils.dmesg import DmesgUtil


class FakeDmesgUtil(DmesgUtil):
    def __init__(self, output=None, exc=None):
        super().__init__()
        self._test_output = output
        self._test_exc = exc
        self.last_cmd = None

    def run_command(self, cmd):
        self.last_cmd = cmd
        if self._test_exc:
            raise self._test_exc
        return self._test_output


@pytest.mark.parametrize(
    "output,expected_lines",
    [
        ("line1\nline2\nline3", ["line1", "line2", "line3"]),
        ("single line", ["single line"]),
        ("", []),
    ],
)
def test_read_dmesg_variants(output, expected_lines):
    util = FakeDmesgUtil(output=output)
    result = util.read_dmesg()
    assert result == expected_lines
    assert util.last_cmd == "/bin/dmesg -T"


def test_read_dmesg_util_exception():
    util = FakeDmesgUtil(exc=UtilException("fail"))
    with pytest.raises(UtilException):
        util.read_dmesg()
    assert util.last_cmd == "/bin/dmesg -T"
