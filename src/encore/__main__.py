import argparse
import logging
from pathlib import Path

import uvicorn

from encore import config, log
from encore.api.app import app
from encore.services.scanner import scanLibrary

loger = logging.getLogger(__name__)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
app_name = "Encore"

def main():
    parser = argparse.ArgumentParser(prog="encore")
    parser.add_argument(
        "--log-level",
        default="INFO",
        type=str.upper,                      # "debug" becomes "DEBUG"
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
    )
    args = parser.parse_args()
    log.setup_logging(level=args.log_level, log_dir=DATA_DIR / "log")
    loger.debug(f"Starting logger in {args.log_level} mode")
    loger.debug(msg="App is launching...")
    loger.debug(msg="Logger started successfully") # Log
    port, work_dir, lib_dirs = config.configValues(PROJECT_ROOT / "encore.toml")
    loger.debug(msg="Config values pulled successfully from toml file using config.py") # Log
    loger.info(msg=f"{app_name} starting on port {port}..., working in {work_dir}, libraries: {lib_dirs}, data_dir {DATA_DIR}") # Log
    list_songs: list = scanLibrary(lib_dirs= lib_dirs)
    loger.debug(msg= f"received {len(list_songs)} songs in {lib_dirs}")
    uvicorn.run(app, host= "0.0.0.0", port=port, log_config=None)
    loger.info(msg= "Encore Stopped")
    
if __name__ == "__main__":
    main()