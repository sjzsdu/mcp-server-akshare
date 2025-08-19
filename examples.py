#!/usr/bin/env python3
"""
AkShare MCP Server Usage Examples
"""

import sys
import os
import json

# Add the src directory to the Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

def example_basic_usage():
    """Basic usage example"""
    print("=== Basic Usage Example ===")
    
    from mcp_server_akshare.wrapper import AkShareWrapper
    wrapper = AkShareWrapper()
    
    # Get all categories
    categories = wrapper.get_categories()
    print(f"Available categories: {list(categories.keys())}")
    
    # Get stock functions
    stock_functions = wrapper.get_function_list('stock')
    print(f"\nFound {len(stock_functions)} stock functions")
    print("First 5 stock functions:")
    for i, func in enumerate(stock_functions[:5]):
        print(f"  {i+1}. {func['name']}: {func['description'][:60]}...")

def example_function_call():
    """Example of calling a specific function"""
    print("\n=== Function Call Example ===")
    
    from mcp_server_akshare.wrapper import AkShareWrapper
    wrapper = AkShareWrapper()
    
    # Try to get stock basic info (this usually works without parameters)
    if 'stock_info_a_code_name' in wrapper.functions:
        print("Calling stock_info_a_code_name()...")
        result = wrapper.call_function('stock_info_a_code_name')
        
        print(f"Success: {result['success']}")
        print(f"Data type: {result['data_type']}")
        print(f"Summary: {result.get('summary', 'N/A')}")
        
        if result['success'] and 'data' in result:
            data = result['data']
            if isinstance(data, list) and len(data) > 0:
                print(f"First record: {data[0]}")

def example_function_info():
    """Example of getting function information"""
    print("\n=== Function Info Example ===")
    
    from mcp_server_akshare.wrapper import AkShareWrapper
    wrapper = AkShareWrapper()
    
    # Get info for a common function
    if 'stock_zh_a_hist' in wrapper.functions:
        func_info = wrapper.functions['stock_zh_a_hist']
        print(f"Function: {func_info['name']}")
        print(f"Description: {func_info['description'][:100]}...")
        print("Parameters:")
        for param_name, param_info in func_info['parameters'].items():
            required = "required" if param_info['required'] else "optional"
            print(f"  - {param_name} ({param_info['type']}, {required})")

def main():
    """Run all examples"""
    try:
        example_basic_usage()
        example_function_call()
        example_function_info()
        
        print("\n=== Examples completed successfully! ===")
        print("\nTo start the MCP server:")
        print("  python3 main.py")
        
    except Exception as e:
        print(f"Error running examples: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
