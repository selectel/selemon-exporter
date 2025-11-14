from types import SimpleNamespace
import os
import pwd
import shutil
import tempfile
from pathlib import Path
from unittest.mock import Mock

import pytest

from mon_collector.collectors.base import BaseCollector


@pytest.mark.parametrize(
    "chown_mode, expect_warning",
    [
        ("ok", False),
        ("key_error", True),
        ("perm_error", True),
    ],
)
def test_write_metrics_variants(tmp_path, monkeypatch, capsys, chown_mode, expect_warning):
    dest = tmp_path / "out.txt"
    collector = BaseCollector()
    collector.collect_metrics = Mock(return_value="metric_line=1\n")
    mkstemp_tmp = {}
    orig_mkstemp = tempfile.mkstemp

    def mkstemp_wrapper(prefix="collector.", dir=None):
        fd, tmp = orig_mkstemp(prefix=prefix, dir=dir)
        mkstemp_tmp["path"] = tmp
        return fd, tmp
    monkeypatch.setattr(tempfile, "mkstemp", mkstemp_wrapper)
    if chown_mode == "ok":
        monkeypatch.setattr(pwd, "getpwnam", lambda name: SimpleNamespace(pw_uid=999, pw_gid=1000))
        chown_mock = Mock()
        monkeypatch.setattr(os, "chown", chown_mock)
    elif chown_mode == "key_error":
        monkeypatch.setattr(pwd, "getpwnam", lambda name: (_ for _ in ()).throw(KeyError("no nobody")))
        chown_mock = Mock()
        monkeypatch.setattr(os, "chown", chown_mock)
    elif chown_mode == "perm_error":
        monkeypatch.setattr(pwd, "getpwnam", lambda name: SimpleNamespace(pw_uid=42, pw_gid=43))
        def chown_raiser(path, uid, gid):
            raise PermissionError("noperms")
        monkeypatch.setattr(os, "chown", chown_raiser)
    else:
        raise RuntimeError("bad chown_mode")
    collector.write_metrics(out_file=str(dest))
    assert dest.exists()
    assert dest.read_text() == "metric_line=1\n"
    tmp_created = mkstemp_tmp.get("path")
    if tmp_created:
        assert not Path(tmp_created).exists()
    captured = capsys.readouterr()
    if expect_warning:
        assert "Warning: Cannot change owner to nobody" in captured.out
    else:
        assert "Warning: Cannot change owner to nobody" not in captured.out
        if chown_mode == "ok":
            chown_mock.assert_called_once_with(str(dest), 999, 1000)


def test_write_metrics_uses_output_file_attribute(tmp_path, monkeypatch):
    dest = tmp_path / "attr_out.txt"
    collector = BaseCollector()
    collector.collect_metrics = Mock(return_value="attr=1\n")
    collector.output_file = str(dest)
    monkeypatch.setattr(pwd, "getpwnam", lambda name: SimpleNamespace(pw_uid=1, pw_gid=1))
    monkeypatch.setattr(os, "chown", Mock())
    collector.write_metrics()
    assert dest.exists()
    assert dest.read_text() == "attr=1\n"


def test_write_metrics_raises_when_no_path(monkeypatch):
    collector = BaseCollector()
    collector.collect_metrics = Mock(return_value="nope\n")
    collector.output_file = None
    with pytest.raises(ValueError):
        collector.write_metrics()