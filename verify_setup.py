"""
Setup Verification Script
========================

This script verifies that all required dependencies are installed and the project
structure is set up correctly.
"""

import sys
import platform
from pathlib import Path
import importlib.util
import subprocess

def check_python_version():
    """Check if the Python version meets requirements."""
    print("\n=== Python Version ===")
    print(f"Python {sys.version}")
    
    major, minor = sys.version_info[:2]
    if major < 3 or (major == 3 and minor < 8):
        print("❌ Python 3.8 or higher is required")
        return False
    
    print("✅ Python version is compatible")
    return True

def check_import(module_name, package_name=None):
    """Check if a module can be imported."""
    if package_name is None:
        package_name = module_name
    
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name} is installed")
        return True
    except ImportError:
        print(f"❌ {package_name} is not installed")
        return False

def check_imports():
    """Check if all required packages are installed."""
    print("\n=== Checking Dependencies ===")
    
    required_packages = [
        "numpy",
        "pandas",
        "scikit-learn",
        "scipy",
        "nltk",
        "rouge_score",
        "sentence_transformers",
        "pytest",
        "matplotlib",
        "plotly",
    ]
    
    all_ok = True
    for pkg in required_packages:
        if not check_import(pkg):
            all_ok = False
    
    return all_ok

def check_project_structure():
    """Check if the project structure is correct."""
    print("\n=== Project Structure ===")
    
    required_dirs = [
        "src/evaluation",
        "tests",
        "examples",
        "data"
    ]
    
    required_files = [
        "src/evaluation/__init__.py",
        "src/evaluation/metrics.py",
        "tests/__init__.py",
        "tests/test_metrics.py",
        "requirements.txt",
        "environment.yml"
    ]
    
    all_ok = True
    
    # Check directories
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists() and path.is_dir():
            print(f"✅ Directory exists: {dir_path}")
        else:
            print(f"❌ Directory missing: {dir_path}")
            all_ok = False
    
    # Check files
    for file_path in required_files:
        path = Path(file_path)
        if path.exists() and path.is_file():
            print(f"✅ File exists: {file_path}")
        else:
            print(f"❌ File missing: {file_path}")
            all_ok = False
    
    return all_ok

def run_tests():
    """Run the test suite."""
    print("\n=== Running Tests ===")
    
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-v"],
            cwd=str(Path(__file__).parent),
            capture_output=True,
            text=True
        )
        
        # Print test output
        print(result.stdout)
        
        if result.returncode == 0:
            print("✅ All tests passed")
            return True
        else:
            print("❌ Some tests failed")
            print("\nTest errors:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

def main():
    """Main function to verify the setup."""
    print("=" * 80)
    print("LLM Evaluations - Setup Verification")
    print("=" * 80)
    
    checks = {
        "Python Version": check_python_version(),
        "Dependencies": check_imports(),
        "Project Structure": check_project_structure(),
        "Tests": run_tests()
    }
    
    print("\n=== Summary ===")
    all_passed = all(checks.values())
    
    for check_name, passed in checks.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{check_name}: {status}")
    
    if all_passed:
        print("\n🎉 All checks passed! Your environment is set up correctly.")
    else:
        print("\n❌ Some checks failed. Please address the issues above.")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
