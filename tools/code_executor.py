"""
Code Executor Module
Execute Python, JavaScript, Java code dynamically with safety controls
"""

import json
from typing import Dict, Any
import subprocess
import tempfile
import os
import sys
from io import StringIO
import contextlib


def execute_python(code: str, timeout: int = 5) -> Dict[str, Any]:
    """
    Execute Python code
    
    Args:
        code: Python code to execute
        timeout: Execution timeout in seconds
    
    Returns:
        Dictionary with execution result
    """
    try:
        # Capture stdout
        output_buffer = StringIO()
        error_buffer = StringIO()
        
        # Safety check - block dangerous operations
        dangerous_keywords = ['import os', 'import subprocess', 'import sys', '__import__', 
                            'eval(', 'exec(', 'open(', 'file(']
        code_lower = code.lower()
        
        for keyword in dangerous_keywords:
            if keyword in code_lower:
                return {
                    "status": "error",
                    "error": "Security violation",
                    "message": f"Code contains potentially dangerous operation: {keyword}",
                    "safe_mode": True
                }
        
        # Execute code
        with contextlib.redirect_stdout(output_buffer), contextlib.redirect_stderr(error_buffer):
            try:
                # Create a restricted namespace
                namespace = {
                    '__builtins__': {
                        'print': print,
                        'len': len,
                        'range': range,
                        'str': str,
                        'int': int,
                        'float': float,
                        'list': list,
                        'dict': dict,
                        'set': set,
                        'tuple': tuple,
                        'sum': sum,
                        'max': max,
                        'min': min,
                        'abs': abs,
                        'round': round,
                        'sorted': sorted,
                        'enumerate': enumerate,
                        'zip': zip,
                        'map': map,
                        'filter': filter,
                    }
                }
                
                exec(code, namespace)
                
            except Exception as e:
                error_buffer.write(str(e))
        
        stdout = output_buffer.getvalue()
        stderr = error_buffer.getvalue()
        
        if stderr:
            return {
                "status": "error",
                "output": stdout,
                "error": stderr,
                "language": "python",
                "message": "Execution completed with errors"
            }
        
        return {
            "status": "success",
            "output": stdout or "Code executed successfully (no output)",
            "language": "python",
            "message": "Python code executed successfully"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "language": "python",
            "message": f"Failed to execute Python code: {str(e)}"
        }


def execute_javascript(code: str, timeout: int = 5) -> Dict[str, Any]:
    """
    Execute JavaScript code using Node.js
    
    Args:
        code: JavaScript code to execute
        timeout: Execution timeout in seconds
    
    Returns:
        Dictionary with execution result
    """
    try:
        # Check if Node.js is available
        try:
            subprocess.run(['node', '--version'], capture_output=True, timeout=2)
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return {
                "status": "error",
                "error": "Node.js not installed",
                "language": "javascript",
                "message": "Node.js is required to execute JavaScript. Install from nodejs.org"
            }
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            # Execute JavaScript
            result = subprocess.run(
                ['node', temp_file],
                capture_output=True,
                text=True,
                timeout=timeout
            )
            
            if result.returncode == 0:
                return {
                    "status": "success",
                    "output": result.stdout or "Code executed successfully (no output)",
                    "language": "javascript",
                    "message": "JavaScript code executed successfully"
                }
            else:
                return {
                    "status": "error",
                    "output": result.stdout,
                    "error": result.stderr,
                    "language": "javascript",
                    "message": "JavaScript execution completed with errors"
                }
        finally:
            # Clean up temp file
            try:
                os.unlink(temp_file)
            except:
                pass
        
    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "error": "Execution timeout",
            "language": "javascript",
            "message": f"Code execution exceeded {timeout} seconds"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "language": "javascript",
            "message": f"Failed to execute JavaScript: {str(e)}"
        }


def execute_java(code: str, timeout: int = 10) -> Dict[str, Any]:
    """
    Execute Java code
    
    Args:
        code: Java code to execute (must include main method)
        timeout: Execution timeout in seconds
    
    Returns:
        Dictionary with execution result
    """
    try:
        # Check if Java is available
        try:
            subprocess.run(['java', '--version'], capture_output=True, timeout=2)
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return {
                "status": "error",
                "error": "Java not installed",
                "language": "java",
                "message": "Java JDK is required to execute Java code"
            }
        
        # Extract class name from code
        class_name = "Main"
        if 'public class' in code:
            # Try to extract class name
            import re
            match = re.search(r'public\s+class\s+(\w+)', code)
            if match:
                class_name = match.group(1)
        
        # Create temporary directory
        with tempfile.TemporaryDirectory() as temp_dir:
            # Write Java file
            java_file = os.path.join(temp_dir, f"{class_name}.java")
            with open(java_file, 'w') as f:
                f.write(code)
            
            # Compile Java
            compile_result = subprocess.run(
                ['javac', java_file],
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=temp_dir
            )
            
            if compile_result.returncode != 0:
                return {
                    "status": "error",
                    "error": compile_result.stderr,
                    "language": "java",
                    "message": "Java compilation failed"
                }
            
            # Execute Java
            run_result = subprocess.run(
                ['java', class_name],
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=temp_dir
            )
            
            if run_result.returncode == 0:
                return {
                    "status": "success",
                    "output": run_result.stdout or "Code executed successfully (no output)",
                    "language": "java",
                    "message": "Java code compiled and executed successfully"
                }
            else:
                return {
                    "status": "error",
                    "output": run_result.stdout,
                    "error": run_result.stderr,
                    "language": "java",
                    "message": "Java execution completed with errors"
                }
        
    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "error": "Execution timeout",
            "language": "java",
            "message": f"Code execution exceeded {timeout} seconds"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "language": "java",
            "message": f"Failed to execute Java: {str(e)}"
        }


def execute_code(code: str, language: str, timeout: int = 5) -> Dict[str, Any]:
    """
    Execute code in specified language
    
    Args:
        code: Code to execute
        language: "python", "javascript", "java"
        timeout: Execution timeout in seconds
    
    Returns:
        Dictionary with execution result
    """
    try:
        language = language.lower()
        
        if language == "python":
            return execute_python(code, timeout)
        elif language in ["javascript", "js", "node"]:
            return execute_javascript(code, timeout)
        elif language == "java":
            return execute_java(code, timeout)
        else:
            return {
                "status": "error",
                "error": "Unsupported language",
                "message": f"Language '{language}' not supported. Use: python, javascript, java"
            }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to execute code: {str(e)}"
        }


def validate_code(code: str, language: str) -> Dict[str, Any]:
    """
    Validate code syntax without executing
    
    Args:
        code: Code to validate
        language: Programming language
    
    Returns:
        Dictionary with validation result
    """
    try:
        language = language.lower()
        
        if language == "python":
            try:
                compile(code, '<string>', 'exec')
                return {
                    "status": "success",
                    "valid": True,
                    "language": "python",
                    "message": "Python code syntax is valid"
                }
            except SyntaxError as e:
                return {
                    "status": "success",
                    "valid": False,
                    "error": str(e),
                    "line": e.lineno,
                    "language": "python",
                    "message": "Python syntax error detected"
                }
        else:
            return {
                "status": "success",
                "valid": True,
                "language": language,
                "message": f"Syntax validation not available for {language}"
            }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to validate code: {str(e)}"
        }


# JSON wrapper functions for MCP tools

def execute_python_json(code: str, timeout: int = 5) -> str:
    """Execute Python code - JSON output"""
    result = execute_python(code, timeout)
    return json.dumps(result, indent=2)


def execute_javascript_json(code: str, timeout: int = 5) -> str:
    """Execute JavaScript - JSON output"""
    result = execute_javascript(code, timeout)
    return json.dumps(result, indent=2)


def execute_java_json(code: str, timeout: int = 10) -> str:
    """Execute Java - JSON output"""
    result = execute_java(code, timeout)
    return json.dumps(result, indent=2)


def execute_code_json(code: str, language: str, timeout: int = 5) -> str:
    """Execute code - JSON output"""
    result = execute_code(code, language, timeout)
    return json.dumps(result, indent=2)


def validate_code_json(code: str, language: str) -> str:
    """Validate code - JSON output"""
    result = validate_code(code, language)
    return json.dumps(result, indent=2)
