#!/usr/bin/env python3
"""
Example usage of the JSON parser.
Demonstrates various ways to use the parser and handle different JSON structures.
"""

from json_parser import parse_json, JSONLexerError, JSONParseError


def example_1_basic_parsing():
    """Example 1: Basic JSON parsing"""
    print("=" * 60)
    print("Example 1: Basic JSON Parsing")
    print("=" * 60)
    
    json_string = '{"name": "Alice", "age": 30, "city": "New York"}'
    
    try:
        result = parse_json(json_string)
        print(f"Input: {json_string}")
        print(f"Parsed: {result}")
        print(f"Name: {result['name']}")
        print(f"Age: {result['age']}")
        print("✓ Success!\n")
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")


def example_2_nested_objects():
    """Example 2: Nested objects"""
    print("=" * 60)
    print("Example 2: Nested Objects")
    print("=" * 60)
    
    json_string = '''
    {
        "user": {
            "name": "Bob",
            "contact": {
                "email": "bob@example.com",
                "phone": "555-1234"
            }
        }
    }
    '''
    
    try:
        result = parse_json(json_string)
        print(f"Parsed structure:")
        print(f"  User name: {result['user']['name']}")
        print(f"  Email: {result['user']['contact']['email']}")
        print(f"  Phone: {result['user']['contact']['phone']}")
        print("✓ Success!\n")
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")


def example_3_arrays():
    """Example 3: Arrays"""
    print("=" * 60)
    print("Example 3: Arrays")
    print("=" * 60)
    
    json_string = '''
    {
        "numbers": [1, 2, 3, 4, 5],
        "fruits": ["apple", "banana", "orange"],
        "mixed": [1, "two", true, null]
    }
    '''
    
    try:
        result = parse_json(json_string)
        print(f"Numbers: {result['numbers']}")
        print(f"Fruits: {result['fruits']}")
        print(f"Mixed array: {result['mixed']}")
        print(f"First fruit: {result['fruits'][0]}")
        print("✓ Success!\n")
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")


def example_4_all_types():
    """Example 4: All JSON value types"""
    print("=" * 60)
    print("Example 4: All JSON Value Types")
    print("=" * 60)
    
    json_string = '''
    {
        "string": "hello world",
        "integer": 42,
        "float": 3.14159,
        "scientific": 1.5e10,
        "negative": -273.15,
        "boolean_true": true,
        "boolean_false": false,
        "null_value": null,
        "empty_object": {},
        "empty_array": []
    }
    '''
    
    try:
        result = parse_json(json_string)
        print("Parsed all types successfully:")
        for key, value in result.items():
            print(f"  {key}: {value} (type: {type(value).__name__})")
        print("✓ Success!\n")
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")


def example_5_escape_sequences():
    """Example 5: String escape sequences"""
    print("=" * 60)
    print("Example 5: String Escape Sequences")
    print("=" * 60)
    
    json_string = r'''
    {
        "quote": "He said \"Hello\"",
        "backslash": "C:\\Users\\Documents",
        "newline": "Line 1\nLine 2",
        "tab": "Column1\tColumn2",
        "unicode": "Smile: \u263A"
    }
    '''
    
    try:
        result = parse_json(json_string)
        print("Parsed strings with escapes:")
        for key, value in result.items():
            print(f"  {key}: {value!r}")
        print("✓ Success!\n")
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")


def example_6_complex_structure():
    """Example 6: Complex nested structure"""
    print("=" * 60)
    print("Example 6: Complex Nested Structure")
    print("=" * 60)
    
    json_string = '''
    {
        "company": "Tech Corp",
        "employees": [
            {
                "id": 1,
                "name": "Alice",
                "role": "Engineer",
                "skills": ["Python", "JavaScript", "Go"]
            },
            {
                "id": 2,
                "name": "Bob",
                "role": "Designer",
                "skills": ["Figma", "Photoshop"]
            }
        ],
        "metadata": {
            "created": "2024-01-01",
            "version": 1.0,
            "active": true
        }
    }
    '''
    
    try:
        result = parse_json(json_string)
        print(f"Company: {result['company']}")
        print(f"Number of employees: {len(result['employees'])}")
        print("\nEmployees:")
        for emp in result['employees']:
            print(f"  - {emp['name']} ({emp['role']})")
            print(f"    Skills: {', '.join(emp['skills'])}")
        print(f"\nMetadata version: {result['metadata']['version']}")
        print("✓ Success!\n")
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")


def example_7_error_handling():
    """Example 7: Error handling"""
    print("=" * 60)
    print("Example 7: Error Handling")
    print("=" * 60)
    
    invalid_examples = [
        ('{"key": "value",}', "Trailing comma"),
        ('{"key": value}', "Unquoted value"),
        ('{key: "value"}', "Unquoted key"),
        ('{"key": "value"', "Missing closing brace"),
        ("{'key': 'value'}", "Single quotes"),
    ]
    
    for json_string, description in invalid_examples:
        print(f"\nTesting: {description}")
        print(f"Input: {json_string}")
        try:
            result = parse_json(json_string)
            print(f"✗ Unexpected success: {result}")
        except (JSONLexerError, JSONParseError) as e:
            print(f"✓ Correctly caught error: {e}")
    
    print()


def example_8_file_parsing():
    """Example 8: Parsing from file"""
    print("=" * 60)
    print("Example 8: Parsing from File")
    print("=" * 60)
    
    # Create a temporary JSON file
    import tempfile
    import os
    
    json_content = '''
    {
        "message": "This JSON was loaded from a file!",
        "timestamp": "2024-01-15T10:30:00Z",
        "data": [1, 2, 3, 4, 5]
    }
    '''
    
    # Write to temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write(json_content)
        temp_file = f.name
    
    try:
        # Read and parse
        with open(temp_file, 'r') as f:
            content = f.read()
        
        result = parse_json(content)
        print(f"Loaded from: {temp_file}")
        print(f"Message: {result['message']}")
        print(f"Data: {result['data']}")
        print("✓ Success!\n")
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")
    finally:
        # Clean up
        os.unlink(temp_file)


def example_9_performance():
    """Example 9: Performance with larger JSON"""
    print("=" * 60)
    print("Example 9: Performance Test")
    print("=" * 60)
    
    import time
    
    # Generate a larger JSON structure
    large_json = '{"items": [' + ','.join([
        f'{{"id": {i}, "name": "Item {i}", "value": {i * 10}}}'
        for i in range(100)
    ]) + ']}'
    
    print(f"Parsing JSON with 100 objects...")
    start_time = time.time()
    
    try:
        result = parse_json(large_json)
        end_time = time.time()
        
        print(f"✓ Successfully parsed {len(result['items'])} items")
        print(f"  Time taken: {(end_time - start_time) * 1000:.2f} ms")
        print(f"  First item: {result['items'][0]}")
        print(f"  Last item: {result['items'][-1]}")
        print()
    except (JSONLexerError, JSONParseError) as e:
        print(f"✗ Error: {e}\n")


def main():
    """Run all examples"""
    print("\n" + "=" * 60)
    print("JSON PARSER - EXAMPLE USAGE")
    print("=" * 60 + "\n")
    
    examples = [
        example_1_basic_parsing,
        example_2_nested_objects,
        example_3_arrays,
        example_4_all_types,
        example_5_escape_sequences,
        example_6_complex_structure,
        example_7_error_handling,
        example_8_file_parsing,
        example_9_performance,
    ]
    
    for example in examples:
        try:
            example()
        except Exception as e:
            print(f"Unexpected error in {example.__name__}: {e}\n")
    
    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == '__main__':
    main()

# Made with Bob
