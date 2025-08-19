#!/usr/bin/env python3
"""
AkShare MCP Server Entry Point
"""

import sys
import os
import asyncio

# Add the src directory to the Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

def main():
    """Main entry point"""
    try:
        from mcp_server_akshare.server import AkShareMCPServer
        server = AkShareMCPServer()
        asyncio.run(server.run())
    except ImportError as e:
        print(f"Import error: {e}")
        print("Please install required dependencies: pip install -r requirements.txt")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nShutting down server...")
        sys.exit(0)
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
