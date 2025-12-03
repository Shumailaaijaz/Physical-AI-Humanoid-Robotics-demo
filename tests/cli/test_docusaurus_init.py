import unittest
from unittest.mock import patch, MagicMock
import os
import shutil
from cli.commands.docusaurus_init import init_docusaurus_project

class TestDocusaurusInit(unittest.TestCase):

    def setUp(self):
        self.test_dir = "./test_temp_dir"
        os.makedirs(self.test_dir, exist_ok=True)

    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)

    @patch('subprocess.run')
    @patch('os.path.exists', return_value=False) # Mock os.path.exists to simulate directory not existing
    def test_init_docusaurus_project_success(self, mock_exists, mock_subprocess_run):
        project_name = "my-docusaurus-site"
        parent_dir = self.test_dir

        init_docusaurus_project(project_name, parent_dir)

        mock_subprocess_run.assert_called_once_with(
            ["npx", "--yes", "create-docusaurus@latest", project_name, "classic"],
            cwd=parent_dir,
            check=True
        )

    @patch('subprocess.run')
    @patch('os.path.exists', return_value=True) # Mock os.path.exists to simulate directory already existing
    def test_init_docusaurus_project_directory_exists(self, mock_exists, mock_subprocess_run):
        project_name = "my-docusaurus-site"
        parent_dir = self.test_dir

        init_docusaurus_project(project_name, parent_dir)

        mock_subprocess_run.assert_not_called()

    @patch('subprocess.run', side_effect=subprocess.CalledProcessError(1, "npx"))
    @patch('os.path.exists', return_value=False)
    def test_init_docusaurus_project_failure(self, mock_exists, mock_subprocess_run):
        project_name = "my-docusaurus-site"
        parent_dir = self.test_dir

        with patch('builtins.print') as mock_print:
            init_docusaurus_project(project_name, parent_dir)
            mock_print.assert_called_with(unittest.mock.ANY) # Check if error message was printed

    @patch('subprocess.run', side_effect=FileNotFoundError)
    @patch('os.path.exists', return_value=False)
    def test_init_docusaurus_project_npx_not_found(self, mock_exists, mock_subprocess_run):
        project_name = "my-docusaurus-site"
        parent_dir = self.test_dir

        with patch('builtins.print') as mock_print:
            init_docusaurus_project(project_name, parent_dir)
            mock_print.assert_called_with("Error: npx command not found. Please ensure Node.js and npm/npx are installed and in your PATH.")

if __name__ == '__main__':
    unittest.main()
