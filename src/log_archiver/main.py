
import logging
from pathlib import Path

import yaml

from .archive import archive_logs


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    config_path = Path("config/config.yaml")

    with config_path.open() as file:
        config = yaml.safe_load(file)

    archive_logs(config)


if __name__ == "__main__":
    main()
