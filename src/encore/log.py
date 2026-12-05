import logging
from logging import Formatter, StreamHandler
from logging.handlers import RotatingFileHandler
from pathlib import Path

log_file_name = "encore.log" # TODO Make the filename as time and date

def setup_logging(level = "INFO", *, log_dir: Path):
    log_dir.mkdir(parents=True, exist_ok=True)
    
    log_file = log_dir / log_file_name
    
    root = logging.getLogger()
    root.setLevel(level=level)
    formatter = Formatter("[%(asctime)s][%(levelname)s]\t%(name)s:\t%(message)s")
    logFileHandler = RotatingFileHandler(log_dir / log_file_name, maxBytes= 1_000_000, backupCount= 3, encoding= "utf-8")
    logStreamHandler = StreamHandler()
    for handler in (logStreamHandler, logFileHandler):
        handler.setFormatter(formatter)
        root.addHandler(handler)

    logging.gatelogger()