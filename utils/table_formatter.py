import pandas as pd
from collections.abc import MutableMapping, MutableSequence

class TableFormatter:
    def __init__(self):
        pass
    
    def format_as_table(self, data):
        """
        Format JSON data as a readable table-like string
        """
        if isinstance(data, list) and data:
            # If it's a list of objects, try to create a table
            if all(isinstance(item, dict) for item in data):
                return self._format_list_of_dicts(data)
            else:
                return self._format_simple_list(data)
        elif isinstance(data, dict):
            # Check if it's a dictionary containing a list of dictionaries (common pattern)
            list_keys = [key for key, value in data.items() if isinstance(value, list) and value]
            if list_keys and all(isinstance(item, dict) for item in data[list_keys[0]]):
                return f"Table for key: '{list_keys[0]}'\n\n" + self._format_list_of_dicts(data[list_keys[0]])
            else:
                return self._format_dict_as_table(data)
        else:
            return self._format_other_data(data)
    
    def _format_list_of_dicts(self, data):
        """Format a list of dictionaries as a table"""
        try:
            if not data:
                return "Empty list"
                
            # Get all unique keys
            all_keys = set()
            for item in data:
                if isinstance(item, dict):
                    all_keys.update(item.keys())
            
            if not all_keys:
                return "No data to display"
                
            # Create header
            header = " | ".join(f"{key:20}" for key in sorted(all_keys))
            separator = "-" * len(header)
            
            lines = [header, separator]
            
            # Create rows
            for item in data:
                if isinstance(item, dict):
                    row = []
                    for key in sorted(all_keys):
                        value = item.get(key, "")
                        # Handle nested structures
                        if isinstance(value, (dict, list)):
                            value_str = f"{type(value).__name__} ({len(value) if hasattr(value, '__len__') else '?'} items)"
                        else:
                            value_str = str(value)
                            
                        # Truncate long values
                        if len(value_str) > 20:
                            value_str = value_str[:17] + "..."
                        row.append(f"{value_str:20}")
                    lines.append(" | ".join(row))
                else:
                    lines.append(str(item))
            
            return "\n".join(lines)
            
        except Exception as e:
            return f"Error formatting table: {str(e)}"
    
    def _format_simple_list(self, data):
        """Format a simple list"""
        lines = ["Index | Value", "------|------"]
        for i, item in enumerate(data):
            value_str = str(item)
            if len(value_str) > 50:
                value_str = value_str[:47] + "..."
            lines.append(f"{i:5} | {value_str}")
        return "\n".join(lines)
    
    def _format_dict_as_table(self, data):
        """Format a dictionary as a table"""
        lines = ["Key | Value", "----|------"]
        for key, value in data.items():
            # Handle nested structures
            if isinstance(value, (dict, list)):
                value_str = f"{type(value).__name__} ({len(value) if hasattr(value, '__len__') else '?'} items)"
            else:
                value_str = str(value)
            
            # Truncate long values
            if len(value_str) > 100:
                value_str = value_str[:97] + "..."
            
            lines.append(f"{key} | {value_str}")
        return "\n".join(lines)
    
    def _format_other_data(self, data):
        """Format other data types"""
        return str(data)
    
    def flatten_json(self, data, parent_key='', sep='.'):
        """
        Flatten nested JSON structure
        """
        items = []
        if isinstance(data, dict):
            for k, v in data.items():
                new_key = f"{parent_key}{sep}{k}" if parent_key else k
                if isinstance(v, (dict, list)):
                    items.extend(self.flatten_json(v, new_key, sep=sep).items())
                else:
                    items.append((new_key, v))
        elif isinstance(data, list):
            for i, v in enumerate(data):
                new_key = f"{parent_key}{sep}{i}" if parent_key else str(i)
                if isinstance(v, (dict, list)):
                    items.extend(self.flatten_json(v, new_key, sep=sep).items())
                else:
                    items.append((new_key, v))
        else:
            items.append((parent_key, data))
            
        return dict(items)