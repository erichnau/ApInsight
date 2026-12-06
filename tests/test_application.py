"""Tests for application resources and configuration management."""

import pytest

from apinsight.paths import resource_path
from apinsight.config_manager import ConfigurationManager


@pytest.mark.parametrize(
    "icon_name",
    [
        "icon2.ico",
        "icon2.png",
        "pan.ico",
        "zoom.ico",
        "zoom_out.ico",
    ]
)
def test_icon_resources(icon_name, monkeypatch, tmp_path):
    """Bundled icons should be accessible from any working directory."""
    monkeypatch.chdir(tmp_path)

    icon_path = resource_path("icons", icon_name)

    assert icon_path.is_absolute()
    assert icon_path.is_file()


def test_default_configuration(tmp_path):
    """A new configuration should contain the default settings."""
    config_file = tmp_path / "settings" / "config.ini"

    manager = ConfigurationManager(config_file)

    assert config_file.is_file()

    assert manager.get_boolean_option(
        "Application", "use_compiled_exe"
    ) is False

    assert manager.get_option("Greyscale", "vmin") == "4"
    assert manager.get_option("Greyscale", "vmax") == "18"


def test_configuration_persistence(tmp_path):
    """Modified settings should persist after reopening the configuration."""
    config_file = tmp_path / "config.ini"

    manager = ConfigurationManager(config_file)

    manager.set_option("Greyscale", "vmin", "6")
    manager.set_option("Greyscale", "vmax", "22")
    manager.save_config()

    reloaded = ConfigurationManager(config_file)

    assert reloaded.get_option("Greyscale", "vmin") == "6"
    assert reloaded.get_option("Greyscale", "vmax") == "22"