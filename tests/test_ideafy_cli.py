import os
from unittest.mock import MagicMock, patch

import pytest
from ideafy_cli import ideafy_cli
import configparser

class MockTraversable:
    def __init__(self, path):
        self.path = path

    def joinpath(self, *args):
        return MockTraversable(os.path.join(self.path, *args))

    def is_dir(self):
        return os.path.isdir(self.path)

    def is_file(self):
        return os.path.isfile(self.path)

    def read_text(self, encoding=None):
        with open(self.path, 'r', encoding=encoding) as f:
            return f.read()

    def iterdir(self):
        for name in os.listdir(self.path):
            yield MockTraversable(os.path.join(self.path, name))

    @property
    def name(self):
        return os.path.basename(self.path)

@pytest.fixture(autouse=True)
def manage_environment():
    # Fixture to set and unset environment variables for tests
    original_key = os.environ.get("GOOGLE_API_KEY")
    original_lc_all = os.environ.get("LC_ALL")

    os.environ["GOOGLE_API_KEY"] = "test_key" # Set a default for most tests
    os.environ["LC_ALL"] = "C"

    yield

    # Restore GOOGLE_API_KEY
    if original_key is not None:
        os.environ["GOOGLE_API_KEY"] = original_key
    elif "GOOGLE_API_KEY" in os.environ:
        del os.environ["GOOGLE_API_KEY"]

    # Restore LC_ALL
    if original_lc_all is not None:
        os.environ["LC_ALL"] = original_lc_all
    elif "LC_ALL" in os.environ:
        del os.environ["LC_ALL"]


def test_main_with_pattern_and_text(fs, capsys):
    """
    Tests the main function with a pattern and text, mocking the Gemini API.
    """
    # Create fake files and directories
    fs.create_dir("/ideafy_cli/patterns/summarize")
    fs.create_file("/ideafy_cli/patterns/summarize/system.md", contents="System prompt for summarize")

    # Mock arguments
    args = MagicMock()
    args.pattern = "summarize"
    args.text = "This is a test."
    args.strategy = None
    args.save = False
    args.list_patterns = False
    args.set_api_key = None
    args.model = "gemini-pro-latest" # Default model

    # Mock the argument parser
    with patch('ideafy_cli.ideafy_cli.argparse.ArgumentParser.parse_args', return_value=args):
        # Mock the Gemini API
        with patch('ideafy_cli.ideafy_cli.genai.GenerativeModel') as mock_model:
            # Configure the mock to return a specific response
            mock_instance = mock_model.return_value
            
            # Mock the streamed response
            mock_chunk1 = MagicMock()
            mock_chunk1.text = "This is "
            mock_chunk2 = MagicMock()
            mock_chunk2.text = "a streamed "
            mock_chunk3 = MagicMock()
            mock_chunk3.text = "summary."
            mock_instance.generate_content.return_value = [mock_chunk1, mock_chunk2, mock_chunk3]

            # Mock importlib.resources.files to use the fake filesystem
            with patch('ideafy_cli.ideafy_cli.resources.files') as mock_files:
                mock_files.return_value = MockTraversable("/ideafy_cli")
                # Call the main function
                ideafy_cli.main()

            # Assert that GenerativeModel was initialized with the correct model
            mock_model.assert_called_once_with("gemini-pro-latest")
            
            # Assert that generate_content was called correctly
            expected_prompt = "System prompt for summarize\n\n\n\nThis is a test."
            mock_instance.generate_content.assert_called_once_with(expected_prompt, stream=True)

            # Assert that the output was printed
            captured = capsys.readouterr()
            assert "This is a streamed summary.\n" in captured.out

def test_main_with_save(fs, capsys):
    """
    Tests the main function with the --save flag.
    """
    # Create fake files and directories
    fs.create_dir("/ideafy_cli/patterns/summarize")
    fs.create_file("/ideafy_cli/patterns/summarize/system.md", contents="System prompt for summarize")
    fs.create_dir("summaries")

    # Mock arguments
    args = MagicMock()
    args.pattern = "summarize"
    args.text = "This is a test to be saved."
    args.strategy = None
    args.save = True
    args.list_patterns = False
    args.set_api_key = None
    args.model = "gemini-pro-latest" # Default model

    # Mock the argument parser
    with patch('ideafy_cli.ideafy_cli.argparse.ArgumentParser.parse_args', return_value=args):
        # Mock the Gemini API
        with patch('ideafy_cli.ideafy_cli.genai.GenerativeModel') as mock_model:
            # Configure the mock to return a specific response
            mock_instance = mock_model.return_value
            
            # Mock the streamed response
            mock_chunk1 = MagicMock()
            mock_chunk1.text = "This is "
            mock_chunk2 = MagicMock()
            mock_chunk2.text = "a saved "
            mock_chunk3 = MagicMock()
            mock_chunk3.text = "summary."
            mock_instance.generate_content.return_value = [mock_chunk1, mock_chunk2, mock_chunk3]

            # Mock importlib.resources.files to use the fake filesystem
            with patch('ideafy_cli.ideafy_cli.resources.files') as mock_files:
                mock_files.return_value = MockTraversable("/ideafy_cli")
                # Call the main function
                ideafy_cli.main()

            # Assert that the output file was created with the correct content
            expected_filename = "This_is_a_test_to.txt"
            filepath = os.path.join("summaries", expected_filename)
            assert os.path.exists(filepath)
            with open(filepath, "r") as f:
                content = f.read()
                assert content == "This is a saved summary."

def test_generate_filename():
    """
    Tests the generate_filename function.
    """
    text = "This is a test to generate a filename."
    filename = ideafy_cli.generate_filename(text)
    assert filename == "This_is_a_test_to.txt"

def test_list_patterns(fs, capsys):
    """
    Tests the list_patterns function.
    """
    # Create fake files and directories
    fs.create_dir("/ideafy_cli/patterns/pattern1")
    fs.create_dir("/ideafy_cli/patterns/pattern2")
    fs.create_file("/ideafy_cli/patterns/not_a_directory")

    # Mock importlib.resources.files to use the fake filesystem
    with patch('ideafy_cli.ideafy_cli.resources.files') as mock_files:
        mock_files.return_value = MockTraversable("/ideafy_cli")
        ideafy_cli.list_patterns()

    # Assert that the output was printed correctly
    captured = capsys.readouterr()
    assert "Available patterns:" in captured.out
    assert "- pattern1" in captured.out
    assert "- pattern2" in captured.out
    assert "not_a_directory" not in captured.out

def test_get_api_key_from_env(fs):
    """
    Tests get_api_key when GOOGLE_API_KEY is set in environment.
    """
    os.environ["GOOGLE_API_KEY"] = "env_key"
    assert ideafy_cli.get_api_key() == "env_key"
    # The fixture will clean up os.environ["GOOGLE_API_KEY"]

def test_get_api_key_from_config(fs):
    """
    Tests get_api_key when GOOGLE_API_KEY is in config file.
    """
    if "GOOGLE_API_KEY" in os.environ:
        del os.environ["GOOGLE_API_KEY"] # Ensure env var is not set
    config_path = os.path.expanduser("~/.ideafy_cli.ini")
    fs.create_file(config_path, contents="[gemini]\napi_key = config_key")
    assert ideafy_cli.get_api_key() == "config_key"

def test_get_api_key_none(fs):
    """
    Tests get_api_key when no API key is set.
    """
    if "GOOGLE_API_KEY" in os.environ:
        del os.environ["GOOGLE_API_KEY"] # Ensure env var is not set
    assert ideafy_cli.get_api_key() is None

def test_set_api_key_in_config(fs, capsys):
    """
    Tests set_api_key_in_config function.
    """
    fs.create_dir(os.path.expanduser("~")) # Create the home directory in the fake filesystem
    config_path = os.path.expanduser("~/.ideafy_cli.ini")
    ideafy_cli.set_api_key_in_config("new_key")
    
    config = configparser.ConfigParser()
    config.read(config_path)
    assert config["gemini"]["api_key"] == "new_key"
    captured = capsys.readouterr()
    assert f"Google API key saved to {config_path}" in captured.out

def test_main_set_api_key(fs, capsys):
    """
    Tests main function with --set-api-key argument.
    """
    fs.create_dir(os.path.expanduser("~")) # Create the home directory in the fake filesystem
    args = MagicMock()
    args.pattern = None
    args.text = None
    args.strategy = None
    args.save = False
    args.list_patterns = False
    args.set_api_key = "cli_key"
    args.model = "gemini-pro-latest" # Default model

    with patch('ideafy_cli.ideafy_cli.argparse.ArgumentParser.parse_args', return_value=args):
        ideafy_cli.main()
    
    config_path = os.path.expanduser("~/.ideafy_cli.ini")
    config = configparser.ConfigParser()
    config.read(config_path)
    assert config["gemini"]["api_key"] == "cli_key"
    captured = capsys.readouterr()
    assert f"Google API key saved to {config_path}" in captured.out

def test_main_api_key_from_config(fs, capsys):
    """
    Tests main function using API key from config file.
    """
    # Create fake files and directories
    fs.create_dir("/ideafy_cli/patterns/summarize")
    fs.create_file("/ideafy_cli/patterns/summarize/system.md", contents="System prompt for summarize")
    fs.create_dir(os.path.expanduser("~")) # Create the home directory in the fake filesystem
    
    config_path = os.path.expanduser("~/.ideafy_cli.ini")
    fs.create_file(config_path, contents="[gemini]\napi_key = config_key")

    # Ensure GOOGLE_API_KEY env var is not set for this test
    if "GOOGLE_API_KEY" in os.environ:
        del os.environ["GOOGLE_API_KEY"]

    # Mock arguments
    args = MagicMock()
    args.pattern = "summarize"
    args.text = "This is a test."
    args.strategy = None
    args.save = False
    args.list_patterns = False
    args.set_api_key = None
    args.model = "gemini-pro-latest" # Default model

    # Mock the argument parser
    with patch('ideafy_cli.ideafy_cli.argparse.ArgumentParser.parse_args', return_value=args):
        # Mock the Gemini API
        with patch('ideafy_cli.ideafy_cli.genai.GenerativeModel') as mock_model:
            # Configure the mock to return a specific response
            mock_instance = mock_model.return_value
            
            # Mock the streamed response
            mock_chunk1 = MagicMock()
            mock_chunk1.text = "This is "
            mock_chunk2 = MagicMock()
            mock_chunk2.text = "a streamed "
            mock_chunk3 = MagicMock()
            mock_chunk3.text = "summary."
            mock_instance.generate_content.return_value = [mock_chunk1, mock_chunk2, mock_chunk3]

            # Mock importlib.resources.files to use the fake filesystem
            with patch('ideafy_cli.ideafy_cli.resources.files') as mock_files:
                mock_files.return_value = MockTraversable("/ideafy_cli")
                # Patch genai.configure
                with patch('ideafy_cli.ideafy_cli.genai.configure') as mock_genai_configure:
                    # Call the main function
                    ideafy_cli.main()

                # Assert that genai.configure was called with the correct API key
                mock_genai_configure.assert_called_once_with(api_key="config_key")
            
            # Assert that GenerativeModel was initialized with the correct model
            mock_model.assert_called_once_with("gemini-pro-latest")

            # Assert that generate_content was called correctly
            expected_prompt = "System prompt for summarize\n\n\n\nThis is a test."
            mock_instance.generate_content.assert_called_once_with(expected_prompt, stream=True)

            # Assert that the output was printed
            captured = capsys.readouterr()
            assert "This is a streamed summary.\n" in captured.out
