import logging
from logging import Formatter, StreamHandler
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

log_file_name = "encore.log"

def setup_logging(level = logging.INFO, *, log_dir: Path):
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / log_file_name
    formatter = Formatter("[%(asctime)s][%(levelname)s][%(name)s]\t:%(message)s")
    logFileHandler = TimedRotatingFileHandler(filename=log_file, when="midnight", backupCount= 14, encoding= "utf-8")
    logStreamHandler = StreamHandler()
    root = logging.getLogger()
    root.setLevel(level=level)
    for handler in (logStreamHandler, logFileHandler):
        handler.setFormatter(formatter)
        root.addHandler(handler)
    logging.getLogger(__name__).debug("Starting Logger...")
