import os
import argparse
from cli.services.mcp_service import MCPService

def fetch_docusaurus_docs(
    library_name: str,
    output_path: str,
    api_key: str,
    mode: str = "code",
    page: int = 1,
    topic: str = None
):
    if not api_key:
        print("Error: MCP_API_KEY environment variable not set. Please set it to proceed.")
        return

    mcp_service = MCPService(api_key)

    print(f"Resolving library ID for '{library_name}'...")
    try:
        resolved_libraries = mcp_service.resolve_library_id(library_name)
        if not resolved_libraries or not resolved_libraries.get("libraries"):
            print(f"No library ID found for '{library_name}'. Please check the name.")
            return

        # Assuming the first result is the most relevant one
        library_id = resolved_libraries["libraries"][0]["id"]
        print(f"Resolved library ID: {library_id}")

        print(f"Fetching documentation for '{library_id}' (mode: {mode}, page: {page}, topic: {topic or 'all'})...")
        docs_content = mcp_service.get_library_docs(library_id, mode=mode, page=page, topic=topic)

        if not docs_content or not docs_content.get("docs"):
            print(f"No documentation found for '{library_id}' with the given parameters.")
            return

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(docs_content["docs"])
        print(f"Documentation successfully saved to {output_path}")

    except requests.exceptions.HTTPError as e:
        print(f"HTTP error during MCP service interaction: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


