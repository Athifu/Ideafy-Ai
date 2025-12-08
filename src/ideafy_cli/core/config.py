import os
import configparser

CONFIG_FILE = os.path.expanduser("~/.ideafy_cli.ini")
CONFIG_SECTION = "gemini"

class Config:
    @staticmethod
    def get_api_key():
        """Retrieves the Google API key from environment variable or config file."""
        api_key = os.environ.get("GOOGLE_API_KEY")
        if api_key:
            return api_key

        config = configparser.ConfigParser()
        config.read(CONFIG_FILE)
        if CONFIG_SECTION in config and "api_key" in config[CONFIG_SECTION]:
            return config[CONFIG_SECTION]["api_key"]
        return None

    @staticmethod
    def set_api_key(api_key):
        """Saves the Google API key to the configuration file."""
        config = configparser.ConfigParser()
        config.read(CONFIG_FILE)
        if CONFIG_SECTION not in config:
            config[CONFIG_SECTION] = {}
        config[CONFIG_SECTION]["api_key"] = api_key
        with open(CONFIG_FILE, "w") as f:
            config.write(f)
        return CONFIG_FILE
