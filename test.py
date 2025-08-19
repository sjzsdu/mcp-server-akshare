#!/usr/bin/env python3
"""
Test script for AkShare MCP Server
"""

import sys
import os

# Add the src directory to the Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

def test_wrapper():
    """Test the AkShare wrapper functionality"""
    try:
        from mcp_server_akshare.wrapper import AkShareWrapper
        
        print("Testing AkShare Wrapper...")
        wrapper = AkShareWrapper()
        
        print(f"Discovered {len(wrapper.functions)} functions")
        print(f"Categories: {list(wrapper.categories.keys())}")
        
        # Test getting function list
        stock_functions = wrapper.get_function_list('stock')
        print(f"Stock functions: {len(stock_functions)}")
        
        if stock_functions:
            print(f"Example stock function: {stock_functions[0]['name']}")
        
        # Test a simple function call if available
        if 'stock_info_a_code_name' in wrapper.functions:
            print("\nTesting function call...")
            result = wrapper.call_function('stock_info_a_code_name')
            print(f"Result type: {result.get('data_type')}")
            print(f"Success: {result.get('success')}")
        
        print("\nWrapper test completed successfully!")
        return True
        
    except Exception as e:
        print(f"Wrapper test failed: {e}")
        return False

def test_imports():
    """Test if all required packages can be imported"""
    try:
        import akshare as ak
        print("✓ akshare imported successfully")
        
        import pandas as pd
        print("✓ pandas imported successfully")
        
        import mcp
        print("✓ mcp imported successfully")
        
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=== AkShare MCP Server Test ===\n")
    
    print("1. Testing imports...")
    if not test_imports():
        print("\nPlease install required dependencies:")
        print("pip install -r requirements.txt")
        return False
    
    print("\n2. Testing wrapper...")
    if not test_wrapper():
        return False
    
    print("\n=== All tests passed! ===")
    print("\nYou can now start the server with:")
    print("python main.py")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
