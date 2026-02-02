# import logging

# def setup_logging():
#     logging.basicConfig(
#         filename="bot.log",
#         level=logging.INFO,
#         format="%(asctime)s | %(levelname)s | %(message)s"
#     )

import logging

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler("bot.log"),
            logging.StreamHandler()
        ]
    )

