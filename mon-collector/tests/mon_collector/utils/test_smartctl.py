import pytest

from mon_collector.utils.base import UtilException
from mon_collector.utils.smartctl import SmartctlUtil


class FakeSmartctlUtil(SmartctlUtil):
    def __init__(self, output=None, exc=None):
        super().__init__()
        self._test_output = output
        self._test_exc = exc
        self.last_cmd = None

    def run_command(self, cmd):
        self.last_cmd = cmd
        if self._test_exc:
            raise self._test_exc
        return self._test_output or '{"ok":1}'


@pytest.mark.parametrize(
    "driver,expected_part",
    [
        ("", "-T permissive /dev/sda"),
        ("ata", "-d ata -T permissive /dev/sda"),
        ("nvme", "-d nvme -T permissive /dev/sda"),
    ],
)
def test_command_format(driver, expected_part):
    util = FakeSmartctlUtil()
    util.run_smartctl("/dev/sda", driver)
    assert expected_part in util.last_cmd


def test_util_exception_propagation():
    util = FakeSmartctlUtil(exc=UtilException("fail"))
    with pytest.raises(UtilException):
        util.run_smartctl("/dev/sda", "nvme")


def test_json_parsing():
    util = FakeSmartctlUtil(output='{"some": "data"}')
    result = util.run_smartctl("/dev/sda", "")
    assert result == {"some": "data"}
