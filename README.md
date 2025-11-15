# JSON Parser - Build Your Own JSON Parser Challenge

A complete JSON parser implementation built from scratch in Python for educational purposes. This project demonstrates lexical analysis, parsing techniques, and recursive descent parsing.

## 🎯 Project Overview

This JSON parser can handle all valid JSON data types:
- **Objects**: `{"key": "value"}`
- **Arrays**: `[1, 2, 3]`
- **Strings**: `"hello world"` (with escape sequences)
- **Numbers**: `42`, `-17`, `3.14`, `1.5e10`
- **Booleans**: `true`, `false`
- **Null**: `null`

## 🏗️ Architecture

The parser consists of two main components:

### 1. Lexer (Tokenizer)
Converts the input string into a stream of tokens:
```
Input: {"key": "value"}
Tokens: LBRACE, STRING("key"), COLON, STRING("value"), RBRACE, EOF
```

### 2. Parser
Uses recursive descent parsing to build Python data structures from tokens:
```
Tokens → parse_value() → parse_object() → Python dict
```

## 📁 Project Structure

```
Build-Your-Own-JSON-Parser/
├── json_parser.py          # Main parser implementation
├── test_runner.py          # Automated test runner
├── tests/                  # Test files organized by step
│   ├── step1/             # Empty object tests
│   ├── step2/             # String key-value tests
│   ├── step3/             # Multiple value types
│   ├── step4/             # Nested objects and arrays
│   └── step5/             # Additional edge cases
├── README.md              # This file
└── LICENSE
```

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher

### Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd Build-Your-Own-JSON-Parser

# Make scripts executable (Unix/Linux/Mac)
chmod +x json_parser.py test_runner.py
```

### Usage

#### Parse a JSON file:
```bash
python3 json_parser.py <filename.json>
```

**Exit codes:**
- `0` - Valid JSON
- `1` - Invalid JSON or error

**Examples:**
```bash
# Valid JSON
python3 json_parser.py tests/step1/valid.json
# Output: Valid JSON
#         Parsed result: {}
# Exit code: 0

# Invalid JSON
python3 json_parser.py tests/step2/invalid.json
# Output: Invalid JSON: Parse error at line 1, column 18: Expected RBRACE, got EOF
# Exit code: 1
```

#### Run all tests:
```bash
python3 test_runner.py
```

This will run all test files and display a summary:
```
JSON Parser Test Runner
============================================================

STEP1
------------------------------------------------------------
  ✓ valid.json
  ✓ invalid.json
  ✓ All 2 tests passed

...

============================================================
OVERALL RESULTS
Total tests: 11
Passed: 11
Failed: 0

🎉 All tests passed!
```

## 📚 Learning Path

### Step 1: Empty Object `{}`
**Goal:** Parse the simplest valid JSON - an empty object.

**Concepts:**
- Token types (LBRACE, RBRACE)
- Basic lexer structure
- Simple parser logic

**Test:**
```bash
python3 json_parser.py tests/step1/valid.json
```

### Step 2: String Key-Value Pairs
**Goal:** Parse objects with string keys and values.

**New Concepts:**
- String tokenization
- Escape sequence handling (`\"`, `\\`, `\n`, etc.)
- Unicode escapes (`\uXXXX`)
- Key-value pair parsing

**Example:**
```json
{"key": "value", "key2": "value2"}
```

### Step 3: Multiple Value Types
**Goal:** Support all JSON primitive types.

**New Concepts:**
- Boolean literals (`true`, `false`)
- Null value
- Number parsing (integers, floats, scientific notation)

**Example:**
```json
{
  "string": "hello",
  "number": 42,
  "float": 3.14,
  "boolean": true,
  "null": null
}
```

### Step 4: Nested Structures
**Goal:** Parse nested objects and arrays.

**New Concepts:**
- Recursive parsing
- Array tokenization and parsing
- Nested object handling

**Example:**
```json
{
  "object": {"nested": "value"},
  "array": [1, 2, 3],
  "mixed": [{"a": 1}, {"b": 2}]
}
```

### Step 5: Edge Cases and Validation
**Goal:** Handle edge cases and provide good error messages.

**Concepts:**
- Deep nesting
- Large numbers
- Empty arrays/objects
- Error reporting with line/column numbers

## 🔍 Implementation Details

### Token Types
```python
class TokenType:
    LBRACE = 'LBRACE'      # {
    RBRACE = 'RBRACE'      # }
    LBRACKET = 'LBRACKET'  # [
    RBRACKET = 'RBRACKET'  # ]
    COLON = 'COLON'        # :
    COMMA = 'COMMA'        # ,
    STRING = 'STRING'      # "..."
    NUMBER = 'NUMBER'      # 123, -45.67
    TRUE = 'TRUE'          # true
    FALSE = 'FALSE'        # false
    NULL = 'NULL'          # null
    EOF = 'EOF'            # End of file
```

### Grammar
The parser implements this JSON grammar:

```
value  = object | array | string | number | true | false | null
object = '{' [pair (',' pair)*] '}'
array  = '[' [value (',' value)*] ']'
pair   = STRING ':' value
```

### Key Features

#### 1. Comprehensive String Handling
- All escape sequences: `\"`, `\\`, `\/`, `\b`, `\f`, `\n`, `\r`, `\t`
- Unicode escapes: `\uXXXX`
- Control character validation

#### 2. Robust Number Parsing
- Integers: `42`, `-17`
- Floats: `3.14`, `-0.5`
- Scientific notation: `1.5e10`, `2.5E-3`
- Leading zero validation (rejects `01`)

#### 3. Error Reporting
Provides detailed error messages with position information:
```
Parse error at line 3, column 15: Expected COLON, got COMMA
```

#### 4. Recursive Descent Parsing
Clean, maintainable code structure with one function per grammar rule:
- `parse_value()` - Entry point for any JSON value
- `parse_object()` - Handles object parsing
- `parse_array()` - Handles array parsing

## 🧪 Testing

### Manual Testing
Test individual files:
```bash
python3 json_parser.py tests/step2/valid.json
python3 json_parser.py tests/step3/invalid.json
```

### Automated Testing
Run all tests:
```bash
python3 test_runner.py
```

### Adding Your Own Tests
Create new test files in the appropriate step directory:

**Valid JSON** (should parse successfully):
```bash
echo '{"test": "value"}' > tests/step5/my_valid_test.json
```

**Invalid JSON** (should fail):
```bash
echo '{"test": value}' > tests/step5/my_invalid_test.json
```

Test files are automatically detected by the test runner:
- Files starting with `valid` are expected to parse successfully
- Files starting with `invalid` are expected to fail

## 🎓 Learning Resources

### Concepts Covered
1. **Lexical Analysis**: Breaking input into tokens
2. **Parsing**: Building data structures from tokens
3. **Recursive Descent**: Top-down parsing technique
4. **State Machines**: For string and number parsing
5. **Error Handling**: Providing useful error messages

### Further Reading
- [JSON Specification (RFC 8259)](https://tools.ietf.org/html/rfc8259)
- [JSON.org Grammar](https://www.json.org/json-en.html)
- [Compilers: Principles, Techniques, and Tools](https://en.wikipedia.org/wiki/Compilers:_Principles,_Techniques,_and_Tools) (Dragon Book)

## 🐛 Common JSON Pitfalls

### 1. Trailing Commas
```json
// ❌ Invalid
{"key": "value",}

// ✅ Valid
{"key": "value"}
```

### 2. Single Quotes
```json
// ❌ Invalid
{'key': 'value'}

// ✅ Valid
{"key": "value"}
```

### 3. Unquoted Keys
```json
// ❌ Invalid
{key: "value"}

// ✅ Valid
{"key": "value"}
```

### 4. Leading Zeros
```json
// ❌ Invalid
{"number": 01}

// ✅ Valid
{"number": 1}
```

### 5. Comments
```json
// ❌ Invalid - JSON doesn't support comments
{
  // This is a comment
  "key": "value"
}

// ✅ Valid
{
  "key": "value"
}
```

## 🔧 API Usage

You can also use the parser as a library:

```python
from json_parser import parse_json, JSONLexerError, JSONParseError

# Parse JSON string
try:
    result = parse_json('{"key": "value"}')
    print(result)  # {'key': 'value'}
except (JSONLexerError, JSONParseError) as e:
    print(f"Error: {e}")

# Parse from file
with open('data.json', 'r') as f:
    content = f.read()
    data = parse_json(content)
```

## 🎯 Challenge Extensions

Want to extend your learning? Try these challenges:

1. **Add JSON formatting**: Pretty-print parsed JSON
2. **JSON validation mode**: Only validate, don't parse
3. **Streaming parser**: Handle large files efficiently
4. **JSON Path support**: Query parsed JSON with paths
5. **Performance optimization**: Benchmark and optimize
6. **JSON Schema validation**: Validate against schemas
7. **Better error recovery**: Continue parsing after errors

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

This is an educational project. Feel free to:
- Add more test cases
- Improve error messages
- Optimize performance
- Add documentation
- Fix bugs

## 🙏 Acknowledgments

This project is based on the "Build Your Own JSON Parser" challenge from [Coding Challenges](https://codingchallenges.fyi/).

## 📧 Contact

If you have questions or suggestions, feel free to open an issue or reach out!

---

**Happy Parsing! 🎉**