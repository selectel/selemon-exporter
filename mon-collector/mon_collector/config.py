import argparse
import os

ALLOWED_ACTIONS = {
    "dmesg": "mon_collector.collectors.dmesg",
    "smartmon": "mon_collector.collectors.smartmon",
}


class AppConfig:
    def __init__(self):
        super().__init__()
        self.config = {}
        self.current_dir = os.path.dirname(os.path.realpath(__file__))
        self.config["verbose"] = False
        self.config["log_level"] = "INFO"
        self.config["log_file"] = "/var/log/mon_collector.log"
        self.config["test_dir"] = "/tmp/mon_collector/tests"
        self.config["deps_file"] = os.path.join(self.current_dir, "system-deps.txt")
        self.config["config_dir"] = os.path.join(self.current_dir, "config")
        self.config["action"] = None

    def load(self):
        self.load_args()
        return self.config

    def parse_args(self):
        argparser = argparse.ArgumentParser(
            prog="mon_collector",
            description="Client-monitoring collector module",
        )

        group = argparser.add_mutually_exclusive_group(required=True)
        group.add_argument(
            "--collector",
            default="dmesg",
            help="Set collector type",
            choices=list(ALLOWED_ACTIONS.keys()),
        )
        argparser.add_argument(
            "-v", "--verbose", action="store_true", help="Enable verbose mode"
        )
        argparser.add_argument(
            "--log_file",
            default=None,
            help=f"Specify the log file location (default: {self.config["log_file"]})",
        )
        argparser.add_argument(
            "--log_level",
            choices=["INFO", "ERROR", "DEBUG"],
            default=None,
            help=f"Set the log level (choices: INFO, ERROR, DEBUG, default: {self.config["log_level"]})",
        )
        argparser.add_argument(
            "--test_dir",
            default=None,
            help=f"Specify the test directory (default: {self.config["test_dir"]})",
        )
        argparser.add_argument(
            "--config_dir",
            default=None,
            help=f"Specify the config directory (default: {self.config["config_dir"]})",
        )
        argparser.add_argument(
            "--deps_file",
            default=None,
            help=f"Specify the file with system dependencies (default: {self.config['deps_file']})",
        )

        return argparser.parse_args()

    def load_args(self) -> None:
        args = self.parse_args()
        self.config["action"] = args.collector

        if args.verbose:
            self.config["verbose"] = args.verbose
        if args.log_file:
            self.config["log_file"] = args.log_file
        if args.log_level:
            self.config["log_level"] = args.log_level

        if args.test_dir:
            self.config["test_dir"] = args.test_dir
        if args.config_dir:
            self.config["config_dir"] = args.config_dir
        if args.deps_file:
            self.config["deps_file"] = args.deps_file
