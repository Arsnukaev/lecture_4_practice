import logging
import os

LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
logging.basicConfig(level=LEVEL, format="%(asctime)s %(levelname)s %(message)s")

def main():
    logging.info("hello from lecture 4")
    logging.debug("verbose details here")

if __name__ == "__main__":
    main()