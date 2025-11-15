#!/usr/bin/env python3
"""
Test runner for the JSON parser.
Runs all tests in the tests directory and reports results.
"""

import os
import sys
import subprocess
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'


def run_test(test_file, expected_valid=True):
    """
    Run a single test file through the JSON parser.
    
    Args:
        test_file: Path to the test file
        expected_valid: Whether the file should be valid JSON
    
    Returns:
        tuple: (passed, message)
    """
    try:
        result = subprocess.run(
            ['python3', 'json_parser.py', str(test_file)],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        actual_valid = (result.returncode == 0)
        
        if actual_valid == expected_valid:
            return True, f"✓ {test_file.name}"
        else:
            if expected_valid:
                return False, f"✗ {test_file.name} - Expected valid, got invalid\n  Error: {result.stderr.strip()}"
            else:
                return False, f"✗ {test_file.name} - Expected invalid, got valid"
    
    except subprocess.TimeoutExpired:
        return False, f"✗ {test_file.name} - Timeout"
    except Exception as e:
        return False, f"✗ {test_file.name} - Error: {str(e)}"


def run_step_tests(step_dir):
    """
    Run all tests for a specific step.
    
    Args:
        step_dir: Path to the step directory
    
    Returns:
        tuple: (total_tests, passed_tests, results)
    """
    results = []
    total = 0
    passed = 0
    
    # Find all test files
    valid_files = sorted(step_dir.glob('valid*.json'))
    invalid_files = sorted(step_dir.glob('invalid*.json'))
    
    # Run valid tests
    for test_file in valid_files:
        total += 1
        success, message = run_test(test_file, expected_valid=True)
        if success:
            passed += 1
        results.append((success, message))
    
    # Run invalid tests
    for test_file in invalid_files:
        total += 1
        success, message = run_test(test_file, expected_valid=False)
        if success:
            passed += 1
        results.append((success, message))
    
    return total, passed, results


def main():
    """Main test runner"""
    print(f"{Colors.BOLD}JSON Parser Test Runner{Colors.END}")
    print("=" * 60)
    
    tests_dir = Path('tests')
    
    if not tests_dir.exists():
        print(f"{Colors.RED}Error: tests directory not found{Colors.END}")
        sys.exit(1)
    
    # Find all step directories
    step_dirs = sorted([d for d in tests_dir.iterdir() if d.is_dir() and d.name.startswith('step')])
    
    if not step_dirs:
        print(f"{Colors.RED}Error: No test directories found{Colors.END}")
        sys.exit(1)
    
    overall_total = 0
    overall_passed = 0
    
    # Run tests for each step
    for step_dir in step_dirs:
        print(f"\n{Colors.BLUE}{Colors.BOLD}{step_dir.name.upper()}{Colors.END}")
        print("-" * 60)
        
        total, passed, results = run_step_tests(step_dir)
        overall_total += total
        overall_passed += passed
        
        # Print results
        for success, message in results:
            if success:
                print(f"  {Colors.GREEN}{message}{Colors.END}")
            else:
                print(f"  {Colors.RED}{message}{Colors.END}")
        
        # Print step summary
        if passed == total:
            print(f"  {Colors.GREEN}✓ All {total} tests passed{Colors.END}")
        else:
            print(f"  {Colors.YELLOW}⚠ {passed}/{total} tests passed{Colors.END}")
    
    # Print overall summary
    print("\n" + "=" * 60)
    print(f"{Colors.BOLD}OVERALL RESULTS{Colors.END}")
    print(f"Total tests: {overall_total}")
    print(f"Passed: {Colors.GREEN}{overall_passed}{Colors.END}")
    print(f"Failed: {Colors.RED}{overall_total - overall_passed}{Colors.END}")
    
    if overall_passed == overall_total:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 All tests passed!{Colors.END}")
        sys.exit(0)
    else:
        percentage = (overall_passed / overall_total * 100) if overall_total > 0 else 0
        print(f"\nSuccess rate: {percentage:.1f}%")
        sys.exit(1)


if __name__ == '__main__':
    main()

# Made with Bob
