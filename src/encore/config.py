import sys
import tomllib
from pathlib import Path


def configValues() -> tuple[int, Path, list[Path]]:
    try:
        with open("encore.toml", 'rb') as f:
            data = tomllib.load(f)
            port: int= int(data["port"])
            lib_dirs = []
            work_dir: Path = Path(data["work_dir"]).resolve()

            for path in data["library_dirs"]:
                path = Path(path).resolve()
                if work_dir.is_relative_to(path):
                    sys.exit(f"Working dir is inside {path}")
                if path.is_dir():
                    lib_dirs.append(path)
                else:
                    print(f"{path} doesn't exists so removed")

            if not lib_dirs:
                sys.exit("No working Library dirs found")

            work_dir.mkdir(parents=True, exist_ok=True)
            
            return (port, work_dir, lib_dirs)

    except FileNotFoundError as e:
        sys.exit(f"encore.toml doesnt exists {e}")
    
    except tomllib.TOMLDecodeError as e:
        sys.exit(f"Typo in encore.toml: {e}")

    except KeyError as e:
        sys.exit(f"There is a missing setting in encore.toml: {e}")

    except ValueError as e:
        sys.exit(f"ValueError found: {e}")