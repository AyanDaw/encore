from pathlib import Path

from encore import config, log

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
app_name = "Encore"

level = "INFO" # TODO Dont know what kind of value it takes

def main():
    log.setup_logging(level=level, log_dir=DATA_DIR / "log")
    # TODO give and show a message logging started + app is launching
    port, work_dir, lib_dirs = config.configValues()
    # TODO Log config values pulled
    print(f"{app_name} starting on port {port}..., working in {work_dir}, libraries: {lib_dirs}, data_dir {DATA_DIR}")
if __name__ == "__main__":
    main()