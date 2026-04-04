"""
Blueprint Manager for Quart.

This module contains the BlueprintManager class which helps
automatically discover and activate Quart blueprints from a directory.

"""

import os
import importlib
import logging
import ast
from pathlib import Path
from quart import Quart, Blueprint

logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')


class BlueprintManager:
    """
    Manages automatic discovery and activation of Quart blueprints.

    This class scans a directory for blueprint modules and registers them
    to a given Quart application.

    Attributes:
        default_dir (str):
            Directory where blueprint modules are stored.
        debugging (bool):
            Enables verbose logging when set to True.
    """

    def __init__(self, app: Quart, default_dir: str = "blueprints", debugging: bool = False):
        """
        Initialize the BlueprintManager.

        Args:
            default_dir (str, optional):
                Directory where blueprints are stored. Defaults to "blueprints".
            debugging (bool, optional):
                Enables debug logging. Defaults to False.
        """
        if debugging:
            logging.getLogger().setLevel(logging.DEBUG)
        else:
            logging.getLogger().setLevel(logging.INFO)

        self.default_dir = default_dir
        self._makedir(default_dir)
        self._activate_blueprints(app)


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

    def _fetch_blueprints(self) -> list[Blueprint]:
        """
        Fetch all blueprint modules from the blueprint directory.

        Returns:
            list[Blueprint]:
                List of loaded blueprint instances.

        Raises:
            ImportError:
                If a blueprint module cannot be imported.
            Exception:
                For unexpected errors during loading.
        """
        try:
            _bp_list = []
            blueprint_path = Path(self.default_dir)
            files = [f for f in blueprint_path.iterdir() 
                    if f.is_file() and f.suffix == '.py']
            
            for file in files:
                _bps = self._find_bp_instance(str(file))
                for _bp_info in _bps:
                    module_name = file.stem
                    if module_name == '__init__':
                        module_name = file.parent.name
                    
                    module = importlib.import_module(f"{self.default_dir}.{module_name}")
                    
                    if hasattr(module, _bp_info['name']):
                        bp_instance = getattr(module, _bp_info['name'])
                        if isinstance(bp_instance, Blueprint):
                            _bp_list.append(bp_instance)
                        else:
                            logging.warning(f"[AI08] {_bp_info['name']} is not a Blueprint instance")
            
            return _bp_list
            
        except Exception as e:
            logging.error(f"[AC02] Some error occurred that I did not anticipate: {e}")
            return []

    def _find_bp_instance(self, file_path: str) -> list[dict]:
        """
        Find Blueprint instances in a Python file using AST parsing.

        Args:
            file_path (str):
                Path to the Python file to parse.

        Returns:
            list[dict]:
                List of dictionaries containing blueprint information.
        """
        try:
            with open(file_path, 'r') as f:
                tree = ast.parse(f.read())

            blueprints = []
        
            for node in ast.walk(tree):
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            if (isinstance(node.value, ast.Call) and 
                                isinstance(node.value.func, ast.Name) and 
                                node.value.func.id == 'Blueprint'):
                                bp_name = target.id
                                args = node.value.args
                                bp_prefix = ast.literal_eval(args[0]) if args else 'unknown'

                                blueprints.append({
                                    'name': bp_name,
                                    'prefix': bp_prefix,
                                    'line': node.lineno
                                })
            return blueprints
        except Exception as e:
            logging.error(f"[AJ09] Error parsing {file_path}: {e}")
            return []

    def _activate_blueprints(self, app: Quart) -> bool:
        """
        Register all discovered blueprints to a Quart app.

        Args:
            app (Quart):
                Quart application instance.

        Returns:
            bool:
                True if all blueprints were activated successfully.

        Raises:
            TypeError:
                If app is not a Quart instance.
            ImportError:
                If blueprints cannot be loaded.
            Exception:
                For unexpected errors.
        """
        try:
            if not isinstance(app, Quart):
                logging.error("[AD03] I am sorry, but the given app is not an instance of the class Quart.")
                raise TypeError("[AD03] app is not an object of the class Quart!")
            
            _bps = self._fetch_blueprints()
            if _bps:
                for _bp in _bps:
                    try:
                        app.register_blueprint(_bp)
                        logging.info(f"[AK10] Successfully registered blueprint: {_bp.name}")
                    except Exception as e:
                        logging.error(f"[AF05] Failed loading a certain blueprint: {_bp.name if hasattr(_bp, 'name') else 'unknown'}")
                        raise ValueError(f"[AF05] Importing blueprint {_bp.name if hasattr(_bp, 'name') else 'unknown'} failed!") from e
                return True
            else:
                raise IndexError("[AE04] No blueprints within folder found!")
                
        except Exception as e:
            logging.error(f"[AH07] A random error occurred somehow: {e}")
            return False