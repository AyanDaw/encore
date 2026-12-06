import logging
import sys
import tomllib
from pathlib import Path


def configValues(toml_file: Path) -> tuple[int, Path, list[Path]]:
    log = logging.getLogger(__name__)
    log.debug(msg="starting config.py")
    try:
        with open(toml_file, 'rb') as f:
            data = tomllib.load(f)
            port: int= int(data["port"])
            lib_dirs = []
            work_dir: Path = Path(data["work_dir"]).resolve()

            for path in data["library_dirs"]:
                path = Path(path).resolve()
                if work_dir.is_relative_to(path):
                    log.error(msg=f"Working dir is inside {path}")
                    sys.exit(f"Working dir is inside {path}")
                if path.is_dir():
                    lib_dirs.append(path)
                else:
                    log.warning(msg= f"{path} doesn't exists so removed from list")

            if not lib_dirs:
                log.error(msg= "No working Library dirs found")
                sys.exit("No working Library dirs found")

            try:
                work_dir.mkdir(parents=True, exist_ok=True)
            except OSError as e:
                log.error(msg=f"Can't create work folder {work_dir}: {e}")
                sys.exit(f"Can't create work folder {work_dir}: {e}")
            
            return (port, work_dir, lib_dirs)

    except FileNotFoundError as e:
        log.error(msg=f"{toml_file} doesnt exists {e}")
        sys.exit(f"{toml_file} doesnt exists {e}")
    
    except tomllib.TOMLDecodeError as e:
        log.error(msg=f"Typo in {toml_file}: {e}")
        sys.exit(f"Typo in {toml_file}: {e}")

    except KeyError as e:
        log.error(msg=f"There is a missing setting in {toml_file}: {e}")
        sys.exit(f"There is a missing setting in {toml_file}: {e}")

    except ValueError as e:
        log.error(msg=f"ValueError found: {e}")
        sys.exit(f"ValueError found: {e}")