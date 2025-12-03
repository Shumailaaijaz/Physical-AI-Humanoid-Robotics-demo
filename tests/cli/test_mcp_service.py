import unittest
from unittest.mock import MagicMock, patch
import os
import requests
from cli.services.mcp_service import MCPService

class TestMCPService(unittest.TestCase):

    def setUp(self):
        self.mock_api_key = "test_api_key"
        self.mcp_service = MCPService(self.mock_api_key)

    @patch('requests.request')
    def test_resolve_library_id_success(self, mock_request):
        mock_response = MagicMock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {"libraries": [{"id": "/org/project", "name": "Project"}]}
        mock_request.return_value = mock_response

        result = self.mcp_service.resolve_library_id("Project")

        mock_request.assert_called_once_with(
            "GET",
            "https://api.context7.com/resolve-library-id",
            headers={"Authorization": f"Bearer {self.mock_api_key}"},
            params={"libraryName": "Project"}
        )
        self.assertEqual(result, {"libraries": [{"id": "/org/project", "name": "Project"}]})

    @patch('requests.request')
    def test_get_library_docs_success(self, mock_request):
        mock_response = MagicMock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {"docs": "some documentation"}
        mock_request.return_value = mock_response

        result = self.mcp_service.get_library_docs("/org/project")

        mock_request.assert_called_once_with(
            "GET",
            "https://api.context7.com/get-library-docs",
            headers={"Authorization": f"Bearer {self.mock_api_key}"},
            params={"context7CompatibleLibraryID": "/org/project", "mode": "code", "page": 1}
        )
        self.assertEqual(result, {"docs": "some documentation"})

    @patch('requests.request')
    def test_request_failure(self, mock_request):
        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError
        mock_request.return_value = mock_response

        with self.assertRaises(requests.exceptions.HTTPError):
            self.mcp_service.resolve_library_id("Invalid Project")

if __name__ == '__main__':
    unittest.main()
