import importlib
import logging
import os
import shutil
import sys
from pathlib import Path

from mon_collector.config import ALLOWED_ACTIONS, AppConfig


class CollectorException(Exception):
    pass


class App:
    DEFAULT_FORMAT = "[%(asctime)s] [%(levelname)s] - %(message)s"

    def __init__(self) -> None:
        self.config = AppConfig().load()
        self.collector_name = f"{self.config.get("action")}Collector"
        self.logger = self.configure_log()

    def configure_log(self):
        logger = logging.getLogger()
        logger.setLevel(logging.DEBUG)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(logging.Formatter(self.DEFAULT_FORMAT))
        logger.addHandler(console_handler)

        log_file = self.config["log_file"]
        log_dir = os.path.dirname(log_file)
        os.makedirs(log_dir, exist_ok=True)
        open(log_file, "a").close()
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(logging.Formatter(self.DEFAULT_FORMAT))
        logger.addHandler(file_handler)
        log_level = self.config["log_level"]

        logger.info(f"[{self.collector_name}-CONFIG] LOG_LEVEL: {log_level}")
        logger.info(f"[{self.collector_name}-CONFIG] LOG_FILE: {self.config['log_file']}")
        logger.info(f"[{self.collector_name}-CONFIG] CONFIG_DIR: {self.config['config_dir']}")
        console_handler.setLevel(
            logging.DEBUG if self.config["verbose"] else getattr(logging, log_level)
        )

        return logger

    def check_system_dependencies(self) -> None:
        deps_path = Path(self.config["deps_file"])
        if not deps_path.exists():
            self.logger.info(
                f"[{self.collector_name}] File {self.config['deps_file']} not found — skip system deps check."
            )
            return

        missing = []
        with deps_path.open() as f:
            for line in f:
                dep = line.strip()
                if not dep or dep.startswith("#"):
                    continue

                if not shutil.which(dep):
                    missing.append(dep)

        if missing:
            self.logger.error(
                f"[{self.collector_name}] These deps are required to install on system: {' '.join(missing)}"
            )
            sys.exit(1)
        else:
            self.logger.info(f"[{self.collector_name}] Successful system deps check.")

    def execute_task(self) -> None:
        action = self.config.get("action")
        if not action:
            raise CollectorException("No action specified.")

        self.logger.info(f"[{self.collector_name}] Running action: {action}")
        try:
            module_path = ALLOWED_ACTIONS[self.config["action"]]
            module = importlib.import_module(module_path)

            action_name = action.capitalize()
            class_name = f"{action_name}Collector"

            self.logger.debug(
                f"[{self.collector_name}] Resolving class {class_name} in {module_path}"
            )

            collector_class = getattr(module, class_name, None)
            if not collector_class:
                raise CollectorException(
                    f"Class '{class_name}' not found in {module_path}"
                )

            instance = collector_class()
            instance.write_metrics()

            self.logger.info(f"[{self.collector_name}] Action completed successfully.")

        except ModuleNotFoundError:
            raise CollectorException(f"Collector '{action}' not found.")
        except Exception as e:
            self.logger.error(f"[{self.collector_name}] Error executing {action}: {str(e)}")
            raise

    def run(self) -> None:
        try:
            self.check_system_dependencies()
            self.execute_task()
            sys.exit(0)
        except Exception as e:
            self.logger.error(f"Return code: 1. Error: {str(e)}")
            sys.exit(1)
