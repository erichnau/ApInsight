"""Manage persistent, user-specific ApInsight settings."""

import configparser
from pathlib import Path

from platformdirs import user_config_dir


DEFAULT_CONFIG = {
    "Application": {
        "use_compiled_exe": "False",
    },
    "Greyscale": {
        "vmin": "4",
        "vmax": "18",
    },
}


class ConfigurationManager:
    """Load, manage and save ApInsight configuration settings."""

    def __init__(self, config_file=None):
        self.config = configparser.ConfigParser()

        if config_file is None:
            config_dir = Path(user_config_dir("ApInsight", appauthor=False))
            self.config_file = config_dir / "config.ini"
        else:
            self.config_file = Path(config_file)

        self.config.read_dict(DEFAULT_CONFIG)
        self.load_config()

        if not self.config_file.exists():
            self.save_config()

    def load_config(self):
        """Load existing configuration settings."""
        self.config.read(self.config_file)

    def get_option(self, section, option):
        """Return a configuration value."""
        return self.config.get(section, option)

    def get_boolean_option(self, section, option):
        """Return a configuration value as a boolean."""
        return self.config.getboolean(section, option)

    def set_option(self, section, option, value):
        """Set a configuration value."""
        if not self.config.has_section(section):
            self.config.add_section(section)

        self.config.set(section, option, str(value))

    def save_config(self):
        """Save configuration settings to disk."""
        self.config_file.parent.mkdir(parents=True, exist_ok=True)

        with self.config_file.open("w", encoding="utf-8") as configfile:
            self.config.write(configfile)