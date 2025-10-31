import json
import os

class JSONHandler:
    def __init__(self):
        pass
    
    def load_json(self, file_path):
        """
        Load JSON data from file
        Returns: (data, error_message)
        """
        try:
            if not os.path.exists(file_path):
                return None, "File does not exist"
                
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                
            return data, None
            
        except json.JSONDecodeError as e:
            return None, f"Invalid JSON format: {str(e)}"
        except UnicodeDecodeError as e:
            # Try with different encoding
            try:
                with open(file_path, 'r', encoding='latin-1') as file:
                    data = json.load(file)
                return data, None
            except:
                return None, f"Encoding error: {str(e)}"
        except PermissionError as e:
            return None, f"Permission denied: {str(e)}"
        except Exception as e:
            return None, f"Error reading file: {str(e)}"
    
    def save_json(self, data, file_path):
        """
        Save JSON data to file
        Returns: (success, error_message)
        """
        try:
            # Create directory if it doesn't exist
            directory = os.path.dirname(file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
            
            with open(file_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=2, ensure_ascii=False)
                
            return True, None
            
        except PermissionError as e:
            return False, f"Permission denied: {str(e)}"
        except Exception as e:
            return False, f"Error saving file: {str(e)}"
    
    def validate_json(self, json_string):
        """
        Validate JSON string
        Returns: (is_valid, error_message, parsed_data)
        """
        try:
            parsed_data = json.loads(json_string)
            return True, None, parsed_data
        except json.JSONDecodeError as e:
            return False, str(e), None
    
    def prettify_json(self, data):
        """
        Convert data to prettified JSON string
        """
        try:
            return json.dumps(data, indent=2, ensure_ascii=False, sort_keys=False)
        except Exception as e:
            return f"Error prettifying JSON: {str(e)}"
    
    def minify_json(self, data):
        """
        Convert data to minified JSON string
        """
        try:
            return json.dumps(data, separators=(',', ':'), ensure_ascii=False)
        except Exception as e:
            return f"Error minifying JSON: {str(e)}"
    
    def is_json_serializable(self, data):
        """
        Check if data is JSON serializable
        """
        try:
            json.dumps(data)
            return True, None
        except (TypeError, ValueError) as e:
            return False, str(e)
    
    def get_json_stats(self, data):
        """
        Get statistics about JSON data
        Returns: dictionary with statistics
        """
        def count_items(obj):
            if isinstance(obj, dict):
                return 1 + sum(count_items(v) for v in obj.values())
            elif isinstance(obj, list):
                return 1 + sum(count_items(item) for item in obj)
            else:
                return 1
        
        try:
            total_items = count_items(data)
            
            stats = {
                'total_items': total_items,
                'depth': self._calculate_depth(data),
                'type': type(data).__name__,
                'size_estimate': len(json.dumps(data, ensure_ascii=False))
            }
            
            if isinstance(data, dict):
                stats['keys_count'] = len(data)
                stats['key_types'] = {str(type(k).__name__): list(data.keys()).count(k) for k in data.keys()}
            elif isinstance(data, list):
                stats['items_count'] = len(data)
                stats['item_types'] = [type(item).__name__ for item in data]
                
            return stats
            
        except Exception as e:
            return {'error': f"Could not calculate stats: {str(e)}"}
    
    def _calculate_depth(self, obj):
        """
        Calculate the depth of JSON object
        """
        if isinstance(obj, dict):
            return 1 + (max(self._calculate_depth(v) for v in obj.values()) if obj else 0)
        elif isinstance(obj, list):
            return 1 + (max(self._calculate_depth(item) for item in obj) if obj else 0)
        else:
            return 0
    
    def filter_json(self, data, search_term, case_sensitive=False):
        """
        Filter JSON data by search term
        Returns filtered data
        """
        def filter_recursive(obj, term):
            if isinstance(obj, dict):
                filtered = {}
                for key, value in obj.items():
                    key_match = term in (key if case_sensitive else key.lower())
                    filtered_value = filter_recursive(value, term)
                    if key_match or filtered_value is not None:
                        filtered[key] = filtered_value
                return filtered if filtered else None
            elif isinstance(obj, list):
                filtered = []
                for item in obj:
                    filtered_item = filter_recursive(item, term)
                    if filtered_item is not None:
                        filtered.append(filtered_item)
                return filtered if filtered else None
            else:
                str_value = str(obj)
                if not case_sensitive:
                    str_value = str_value.lower()
                    term = term.lower()
                return obj if term in str_value else None
        
        if not search_term:
            return data
            
        return filter_recursive(data, search_term)