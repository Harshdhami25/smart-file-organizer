import os
import shutil
from src.config import FOLDER_PATH, FILE_TYPES

class FileOrganizer:
    def __init__(self, logger):
        self.logger = logger

    def organize(self):
        if not os.path.exists(FOLDER_PATH):
            self.logger.error("Folder does not exist: %s", FOLDER_PATH)
            return False

        for file_name in os.listdir(FOLDER_PATH):
            file_path = os.path.join(FOLDER_PATH, file_name)

            if os.path.isdir(file_path):
                continue

            ext = os.path.splitext(file_name)[1].lower()

            moved = False
            for folder, ext_list in FILE_TYPES.items():
                if ext in ext_list:
                    self._move(file_path, folder, file_name)
                    moved = True
                    break

            if not moved:
                self._move(file_path, "Others", file_name)

        self.logger.info("File organization completed.")
        return True

    def _move(self, file_path, folder_name, file_name):
        target_folder = os.path.join(FOLDER_PATH, folder_name)
        os.makedirs(target_folder, exist_ok=True)
        shutil.move(file_path, os.path.join(target_folder, file_name))
        self.logger.info("Moved: %s → %s", file_name, folder_name)
