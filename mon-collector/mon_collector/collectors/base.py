import os
import pwd
import shutil
import tempfile
from pathlib import Path
from typing import Optional


class BaseCollector:

    def __init__(self):
        self.output_file: Optional[Path] = None

    def collect_metrics(self):
        raise NotImplementedError(
            "The collect_metrics method must be implemented in a child class."
        )

    def write_metrics(self, out_file=None):
        metrics_str = self.collect_metrics()
        path = out_file or self.output_file
        if not path:
            raise ValueError("The output_file for recording metrics is not specified")

        os.makedirs(os.path.dirname(path), exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix="collector.", dir=os.path.dirname(path))
        try:
            with os.fdopen(fd, "w") as f:
                f.write(metrics_str)
            shutil.move(tmp, path)
            nobody_uid = pwd.getpwnam('nobody').pw_uid
            nobody_gid = pwd.getpwnam('nobody').pw_gid
            os.chown(path, nobody_uid, nobody_gid)
        except (KeyError, PermissionError) as e:
            print(f"Warning: Cannot change owner to nobody: {e}")
        finally:
            if os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except Exception:
                    pass
