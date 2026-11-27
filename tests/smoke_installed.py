import os
import subprocess
import sys
import sysconfig
import tempfile
from importlib import metadata
from pathlib import Path

import jakewordfreq
from jakewordfreq._vendor import cjktable
from jakewordfreq.core.render import render_table


def main() -> None:
    dist = metadata.distribution("jakewordfreq")
    assert dist.metadata["Name"] == "jakewordfreq"
    assert dist.version == "1.0.1"
    assert jakewordfreq.__version__ == "1.0.1"
    assert dist.metadata["Requires-Python"] == ">=3.9"
    assert not dist.requires

    source_root = Path(__file__).resolve().parent.parent
    for module in (jakewordfreq, cjktable):
        module_path = Path(module.__file__).resolve()
        assert source_root not in module_path.parents, module_path

    top = render_table([("a", 2), ("b", 1), ("c", 1)], top=2)
    assert "50.0%" in top
    assert "66.7%" not in top
    all_rows = render_table([("a", 1), ("b", 1)], top=0)
    assert "a" in all_rows and "b" in all_rows

    executable = Path(sysconfig.get_path("scripts")) / (
        "jakewordfreq.exe" if os.name == "nt" else "jakewordfreq"
    )
    assert executable.is_file(), executable

    env = {**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"}
    with tempfile.TemporaryDirectory() as workdir:
        version = subprocess.run(
            [sys.executable, "-m", "jakewordfreq", "--version"],
            capture_output=True, cwd=workdir, env=env, check=True,
        )
        assert version.stdout.decode("utf-8").splitlines() == ["jakewordfreq 1.0.1"]
        assert version.stderr == b""

        help_result = subprocess.run(
            [sys.executable, "-m", "jakewordfreq", "--help"],
            capture_output=True, cwd=workdir, env=env, check=True,
        )
        assert "中英混排" in help_result.stdout.decode("utf-8")
        assert help_result.stderr == b""

        table = subprocess.run(
            [sys.executable, "-m", "jakewordfreq", "--top", "3"],
            input="你好 世界 你好".encode("utf-8"),
            capture_output=True, cwd=workdir, env=env, check=True,
        )
        assert "你好" in table.stdout.decode("utf-8")
        assert table.stderr == b""

        console = subprocess.run(
            [str(executable), "--top", "0"],
            input="a b".encode("utf-8"),
            capture_output=True, cwd=workdir, env=env, check=True,
        )
        assert "显示前 2 个" in console.stdout.decode("utf-8")
        assert console.stderr == b""

        invalid = subprocess.run(
            [str(executable), "--top", "-1"],
            input=b"abc", capture_output=True, cwd=workdir, env=env,
        )
        assert invalid.returncode == 1
        assert invalid.stdout == b""
        stderr = invalid.stderr.decode("utf-8")
        assert "--top 不能为负" in stderr
        assert "Traceback" not in stderr

    print("installed jakewordfreq 1.0.1 smoke: OK")


if __name__ == "__main__":
    main()
