import logging

#debug, info, warning, error, critical
def configure_logger():
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                        filename="test.log",
                        filemode="a"
                        )

