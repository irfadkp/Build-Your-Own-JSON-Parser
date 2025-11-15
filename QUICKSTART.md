# Quick Start Guide - JSON Parser

This guide will help you get started with the JSON parser in 5 minutes!

## 🚀 Installation

```bash
# No installation needed! Just Python 3.6+
python3 --version  # Check your Python version
```

## 📖 Basic Usage

### 1. Parse a Simple JSON File

Create a test file:
```bash
echo '{"name": "Alice", "age": 30}' > test.json
```

Parse it:
```bash
python3 json_parser.py test.json
```

Output:
```
Valid JSON
Parsed result: {'name': 'Alice', 'age': 30}
```

### 2. Test with Invalid JSON

Create an invalid file:
```bash
echo '{"name": "Alice",}' > invalid.json
```

Parse it:
```bash
python3 json_parser.py invalid.json
```

Output:
```
Invalid JSON: Parse error at line 1, column 18: Expected STRING, got RBRACE
```

### 3. Run All Tests

```bash
python3 test_runner.py
```

You should see all tests passing! ✅

## 🎯 Try These Examples

### Example 1: Empty Object
```bash
python3 json_parser.py tests/step1/valid.json
```

### Example 2: Nested Objects
```bash
python3 json_parser.py tests/step4/valid2.json
```

### Example 3: All Value Types
```bash
python3 json_parser.py tests/step3/valid.json
```

## 💻 Use as a Library

Create a Python script `example.py`:

```python
from json_parser import parse_json

# Parse JSON string
data = parse_json('{"hello": "world"}')
print(data)  # {'hello': 'world'}

# Parse complex JSON
complex_json = '''
{
  "users": [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25}
  ],
  "total": 2
}
'''

result = parse_json(complex_json)
print(result['users'][0]['name'])  # Alice
```

Run it:
```bash
python3 example.py
```

## 🧪 Understanding the Steps

### Step 1: Empty Object
**What it tests:** Basic structure
```json
{}
```

### Step 2: String Values
**What it tests:** String parsing, key-value pairs
```json
{"key": "value"}
```

### Step 3: All Types
**What it tests:** Numbers, booleans, null
```json
{
  "string": "hello",
  "number": 42,
  "boolean": true,
  "null": null
}
```

### Step 4: Nested Structures
**What it tests:** Objects and arrays
```json
{
  "object": {"nested": "value"},
  "array": [1, 2, 3]
}
```

## 🎓 Learning Exercise

Try parsing these yourself:

### Exercise 1: Create a valid JSON file
```bash
cat > exercise1.json << 'EOF'
{
  "name": "JSON Parser",
  "version": 1.0,
  "features": ["lexer", "parser", "error handling"],
  "active": true
}
EOF

python3 json_parser.py exercise1.json
```

### Exercise 2: Find the error
```bash
cat > exercise2.json << 'EOF'
{
  "name": "Test",
  "value": 123,
}
EOF

python3 json_parser.py exercise2.json
# Can you spot the error? (Hint: trailing comma)
```

### Exercise 3: Nested arrays
```bash
cat > exercise3.json << 'EOF'
{
  "matrix": [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
  ]
}
EOF

python3 json_parser.py exercise3.json
```

## 🔍 Debugging Tips

### Check Exit Codes
```bash
python3 json_parser.py test.json
echo $?  # 0 = valid, 1 = invalid
```

### Use in Shell Scripts
```bash
if python3 json_parser.py config.json; then
    echo "Config is valid!"
else
    echo "Config has errors!"
fi
```

### Capture Output
```bash
python3 json_parser.py test.json > output.txt 2>&1
cat output.txt
```

## 📚 Next Steps

1. **Read the full README.md** for detailed documentation
2. **Explore the code** in `json_parser.py` to understand how it works
3. **Add your own tests** in `tests/step5/`
4. **Try the challenge extensions** mentioned in README.md

## 🐛 Common Issues

### Issue: "python3: command not found"
**Solution:** Use `python` instead of `python3`

### Issue: "Permission denied"
**Solution:** Make the script executable:
```bash
chmod +x json_parser.py
```

### Issue: "Module not found"
**Solution:** Make sure you're in the project directory:
```bash
cd Build-Your-Own-JSON-Parser
```

## 🎉 You're Ready!

You now know how to:
- ✅ Parse JSON files
- ✅ Run tests
- ✅ Use the parser as a library
- ✅ Debug JSON errors

Happy parsing! 🚀