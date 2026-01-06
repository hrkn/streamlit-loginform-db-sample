import logging

import auth

logging.basicConfig(level=logging.DEBUG)
LOGGER = logging.getLogger(__name__)


def main():
    auth.authenticate()


if __name__ == "__main__":
    main()
