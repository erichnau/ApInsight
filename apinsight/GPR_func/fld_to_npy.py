"""Interface to the optional compiled FLD-to-NumPy converter."""

import os
import platform
import subprocess
from pathlib import Path


def get_converter_path():
    """Locate the optional compiled FLD converter."""
    if platform.system() != "Windows":
        return None

    # Allow an explicitly configured external executable.
    configured_path = os.environ.get("APINSIGHT_FLD_CONVERTER")

    if configured_path:
        executable = Path(configured_path).expanduser()
        return executable if executable.is_file() else None

    # Support the executable in a source repository.
    repository_root = Path(__file__).resolve().parents[2]

    executable = (
        repository_root / "cpp_fld_to_npy" / "fld_to_npy.exe"
    )

    return executable if executable.is_file() else None


def converter_available():
    """Return whether the compiled converter is available."""
    return get_converter_path() is not None


def process_fld_with_cpp(input_fld, output_npy):
    """Convert an FLD file using the optional C++ executable."""
    executable = get_converter_path()

    if executable is None:
        raise FileNotFoundError(
            "The optional C++ FLD converter is not available."
        )

    result = subprocess.run(
        [str(executable), str(input_fld), str(output_npy)],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(
            f"C++ FLD conversion failed: {result.stderr}"
        )

    if not Path(output_npy).is_file():
        raise RuntimeError(
            "The C++ converter did not produce an NPY file."
        )

    print(result.stdout)