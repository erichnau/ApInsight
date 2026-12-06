"""Tests for the optional compiled FLD converter and Python fallback."""

import pytest

from apinsight.GPR_func import fld_to_npy
from apinsight.GPR_func import read_fld


def test_converter_unavailable(monkeypatch):
    """The converter should report when no executable is available."""
    monkeypatch.setattr(
        fld_to_npy, "get_converter_path", lambda: None
    )

    assert fld_to_npy.converter_available() is False


def test_missing_converter_raises_error(monkeypatch):
    """Calling an unavailable converter should raise FileNotFoundError."""
    monkeypatch.setattr(
        fld_to_npy, "get_converter_path", lambda: None
    )

    with pytest.raises(FileNotFoundError):
        fld_to_npy.process_fld_with_cpp(
            "example.fld", "example.npy"
        )


def test_python_fallback_when_converter_missing(
    monkeypatch, tmp_path
):
    """FLD conversion should fall back to Python if C++ is unavailable."""
    monkeypatch.setattr(
        fld_to_npy, "converter_available", lambda: False
    )

    expected_result = object()

    def mock_python_converter(file_path, overwrite=False):
        assert file_path == str(tmp_path / "example.fld")
        assert overwrite is False
        return expected_result

    monkeypatch.setattr(
        read_fld,
        "define_fld_parameters",
        mock_python_converter
    )

    result = read_fld.define_fld_parameters_cpp(
        str(tmp_path / "example.fld")
    )

    assert result is expected_result


def test_python_fallback_when_converter_fails(
    monkeypatch, tmp_path
):
    """A failed C++ conversion should trigger Python processing."""
    monkeypatch.setattr(
        fld_to_npy, "converter_available", lambda: True
    )

    def failing_converter(input_fld, output_npy):
        raise RuntimeError("Simulated converter failure")

    monkeypatch.setattr(
        fld_to_npy,
        "process_fld_with_cpp",
        failing_converter
    )

    expected_result = object()

    monkeypatch.setattr(
        read_fld,
        "define_fld_parameters",
        lambda file_path, overwrite=False: expected_result
    )

    result = read_fld.define_fld_parameters_cpp(
        str(tmp_path / "example.fld")
    )

    assert result is expected_result