"""
Blueprint Adder for Quart.

This module contains the BlueprintAdder class which helps
automatically add new Blueprints to a directory. Usefull for
static webpages and other server applications that do not need
to much work.

"""

import os
import sys
import logging

logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

class BlueprintAdder:

    def __init__(self, default_folder: str = "blueprints", debugging: bool = False):
        self._default_folder = default_folder
        self._debugging = debugging

    def _makedir(self, name: str = "blueprints") -> bool:
        """
        Create the blueprint directory if it does not exist.

        Args:
            name (str):
                Directory name to create.

        Returns:
            bool:
                True if directory exists or was created successfully,
                False otherwise.
        """
        try:
            if name not in os.listdir():
                logging.info("[AA00] Creating blueprint directory: %s", name)
                os.mkdir(name)
                return name in os.listdir()
            return True
        except Exception as e:
            logging.error("[AB01] Error while creating directory: %s", e)
            return False
