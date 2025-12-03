import unittest
from unittest.mock import patch, MagicMock
import os
import requests
from cli.commands.mcp_fetch import fetch_docusaurus_docs
from cli.services.mcp_service import MCPService # Import MCPService

class TestMCPFetch(unittest.TestCase):

    def setUp(self):
        self.mock_api_key = "test_api_key"
        self.test_output_path = "./test_docs/library_docs.md"
        os.makedirs(os.path.dirname(self.test_output_path), exist_ok=True)

    def tearDown(self):
        if os.path.exists(os.path.dirname(self.test_output_path)):
            os.rmdir(os.path.dirname(self.test_output_path)) # Use os.rmdir for empty directory

    @patch('cli.services.mcp_service.MCPService.resolve_library_id')
    @patch('cli.services.mcp_service.MCPService.get_library_docs')
    @patch('builtins.open', new_callable=unittest.mock.mock_open)
    @patch('os.makedirs')
    def test_fetch_docusaurus_docs_success(self, mock_makedirs, mock_open, mock_get_library_docs, mock_resolve_library_id):
        mock_resolve_library_id.return_value = {"libraries": [{"id": "/org/project", "name": "Project"}]}
        mock_get_library_docs.return_value = {"docs": "# Docusaurus Docs"}

        fetch_docusaurus_docs("Project", self.test_output_path, self.mock_api_key)

        mock_resolve_library_id.assert_called_once_with("Project")
        mock_get_library_docs.assert_called_once_with("/org/project", mode="code", page=1, topic=None)
        mock_open.assert_called_once_with(self.test_output_path, "w", encoding="utf-8")
        mock_open().write.assert_called_once_with("# Docusaurus Docs")

    @patch('builtins.print')
    def test_fetch_docusaurus_docs_no_api_key(self, mock_print):
        fetch_docusaurus_docs("Project", self.test_output_path, None)
        mock_print.assert_called_with("Error: MCP_API_KEY environment variable not set. Please set it to proceed.")

    @patch('cli.services.mcp_service.MCPService.resolve_library_id', return_value={"libraries": []})
    @patch('builtins.print')
    def test_fetch_docusaurus_docs_no_library_id(self, mock_print, mock_resolve_library_id):
        fetch_docusaurus_docs("Project", self.test_output_path, self.mock_api_key)
        mock_print.assert_called_with("No library ID found for 'Project'. Please check the name.")

    @patch('cli.services.mcp_service.MCPService.resolve_library_id', return_value={"libraries": [{"id": "/org/project"}]})
    @patch('cli.services.mcp_service.MCPService.get_library_docs', return_value={"docs": None})
    @patch('builtins.print')
    def test_fetch_docusaurus_docs_no_documentation(self, mock_print, mock_get_library_docs, mock_resolve_library_id):
        fetch_docusaurus_docs("Project", self.test_output_path, self.mock_api_key)
        mock_print.assert_called_with("No documentation found for '/org/project' with the given parameters.")

    @patch('cli.services.mcp_service.MCPService.resolve_library_id', side_effect=requests.exceptions.HTTPError)
    @patch('builtins.print')
    def test_fetch_docusaurus_docs_http_error(self, mock_print, mock_resolve_library_id):
        fetch_docusaurus_docs("Project", self.test_output_path, self.mock_api_key)
        mock_print.assert_called_with(unittest.mock.ANY) # Checks if an error message was printed

    @patch('cli.services.mcp_service.MCPService.resolve_library_id', side_effect=Exception("Test error"))
    @patch('builtins.print')
    def test_fetch_docusaurus_docs_general_error(self, mock_print, mock_resolve_library_id):
        fetch_docusaurus_docs("Project", self.test_output_path, self.mock_api_key)
        mock_print.assert_called_with("An unexpected error occurred: Test error")


if __name__ == '__main__':
    unittest.main()
