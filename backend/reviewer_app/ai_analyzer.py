"""
AI Code Analyzer Module - Analyzes code for issues and provides suggestions
"""
import re
from .models import IssueAnalysis


def analyze_code(code_snippet):
    """
    Analyze code for security, performance, style, and logic issues
    This is an AI-like analyzer using pattern matching and heuristics
    """
    code = code_snippet.code_content
    language = code_snippet.language
    
    analysis = {
        'security_issues': [],
        'performance_issues': [],
        'code_style_issues': [],
        'logic_errors': [],
        'suggestions': [],
    }
    
    # Security checks
    security_issues = check_security(code, language)
    analysis['security_issues'] = security_issues
    
    # Performance checks
    performance_issues = check_performance(code, language)
    analysis['performance_issues'] = performance_issues
    
    # Code style checks
    style_issues = check_code_style(code, language)
    analysis['code_style_issues'] = style_issues
    
    # Logic checks
    logic_issues = check_logic(code, language)
    analysis['logic_errors'] = logic_issues
    
    # Generate suggestions
    suggestions = generate_suggestions(analysis, language)
    analysis['suggestions'] = suggestions
    
    # Calculate overall quality
    quality_score = calculate_quality_score(analysis, code)
    
    # Create or update issue analysis
    issue_analysis, created = IssueAnalysis.objects.get_or_create(
        code_snippet=code_snippet,
        defaults={
            'security_issues': '\n'.join(security_issues) if security_issues else 'No security issues detected',
            'performance_issues': '\n'.join(performance_issues) if performance_issues else 'No performance issues detected',
            'code_style_issues': '\n'.join(style_issues) if style_issues else 'No code style issues detected',
            'logic_errors': '\n'.join(logic_issues) if logic_issues else 'No logic errors detected',
            'suggestions': '\n'.join(suggestions) if suggestions else 'Code looks good',
            'overall_quality': quality_score
        }
    )
    
    if not created:
        issue_analysis.security_issues = '\n'.join(security_issues) if security_issues else 'No security issues detected'
        issue_analysis.performance_issues = '\n'.join(performance_issues) if performance_issues else 'No performance issues detected'
        issue_analysis.code_style_issues = '\n'.join(style_issues) if style_issues else 'No code style issues detected'
        issue_analysis.logic_errors = '\n'.join(logic_issues) if logic_issues else 'No logic errors detected'
        issue_analysis.suggestions = '\n'.join(suggestions) if suggestions else 'Code looks good'
        issue_analysis.overall_quality = quality_score
        issue_analysis.save()
    
    return analysis


def check_security(code, language):
    """Check for security vulnerabilities"""
    issues = []
    
    # Common security patterns
    security_patterns = [
        (r'eval\s*\(', 'Avoid using eval() - high security risk'),
        (r'exec\s*\(', 'Avoid using exec() - high security risk'),
        (r'__import__\s*\(', 'Avoid using __import__() dynamically'),
        (r'pickle\.loads', 'Pickle with untrusted data is dangerous'),
        (r'SQL.*=.*\+.*[\"\']', 'Possible SQL injection vulnerability'),
        (r'password\s*=', 'Hard-coded password found'),
        (r'secret\s*=', 'Hard-coded secret found'),
        (r'api_key\s*=', 'Hard-coded API key found'),
    ]
    
    for pattern, message in security_patterns:
        if re.search(pattern, code, re.IGNORECASE):
            issues.append(message)
    
    return issues


def check_performance(code, language):
    """Check for performance issues"""
    issues = []
    
    # Performance patterns
    performance_patterns = [
        (r'for.*in.*for.*in', 'Nested loops detected - consider optimization'),
        (r'while\s*True', 'Infinite loop detected - ensure proper exit condition'),
        (r'\+\s*str\(', 'String concatenation in loop - use join() instead'),
        (r'sleep\(', 'sleep() call found - use async/await if possible'),
    ]
    
    for pattern, message in performance_patterns:
        if re.search(pattern, code):
            issues.append(message)
    
    # Check for large functions
    lines = code.split('\n')
    if len(lines) > 100:
        issues.append('Function/file is very long - consider breaking it into smaller parts')
    
    return issues


def check_code_style(code, language):
    """Check for code style issues"""
    issues = []
    
    lines = code.split('\n')
    
    # Check for long lines
    long_lines = [i for i, line in enumerate(lines) if len(line) > 100]
    if long_lines:
        issues.append(f'Line(s) {long_lines} exceed 100 characters - consider breaking them up')
    
    # Check for trailing whitespace
    trailing_ws = [i for i, line in enumerate(lines) if line and line[-1].isspace()]
    if trailing_ws:
        issues.append(f'Trailing whitespace found on line(s) {trailing_ws}')
    
    # Check for multiple blank lines
    if '\n\n\n' in code:
        issues.append('Multiple consecutive blank lines found - remove extra blank lines')
    
    # Check for inconsistent indentation
    if '\t' in code and '    ' in code:
        issues.append('Mixed tabs and spaces detected - use consistent indentation')
    
    return issues


def check_logic(code, language):
    """Check for potential logic errors"""
    issues = []
    
    # Logic error patterns
    logic_patterns = [
        (r'if\s+\w+\s*==\s*True', 'Unnecessary comparison with True - use if var instead'),
        (r'if\s+\w+\s*==\s*False', 'Unnecessary comparison with False - use if not var instead'),
        (r'if.*and.*or', 'Complex boolean logic - consider parentheses for clarity'),
    ]
    
    for pattern, message in logic_patterns:
        if re.search(pattern, code):
            issues.append(message)
    
    # Check for undefined variables usage patterns
    if 'except:' in code:
        issues.append('Bare except clause found - specify exception types')
    
    return issues


def generate_suggestions(analysis, language):
    """Generate improvement suggestions based on analysis"""
    suggestions = []
    
    if analysis['security_issues']:
        suggestions.append('Fix security issues immediately - they pose risks to your application')
    
    if len(analysis['performance_issues']) > 2:
        suggestions.append('Multiple performance issues found - consider refactoring for better efficiency')
    
    if analysis['code_style_issues']:
        suggestions.append('Follow consistent code style guidelines for better readability')
    
    if analysis['logic_errors']:
        suggestions.append('Review logic errors to ensure code behaves as intended')
    
    if not any(analysis.values()):
        suggestions.append('✓ Code quality is excellent! Keep up the good work')
    
    return suggestions


def calculate_quality_score(analysis, code):
    """Calculate overall code quality score (0-100)"""
    score = 100
    lines = len(code.split('\n'))
    
    # Deduct points for issues
    score -= len(analysis['security_issues']) * 15
    score -= len(analysis['performance_issues']) * 10
    score -= len(analysis['code_style_issues']) * 5
    score -= len(analysis['logic_errors']) * 10
    
    # Deduct points for code length
    if lines > 200:
        score -= 10
    elif lines > 100:
        score -= 5
    
    # Ensure score is between 0 and 100
    return max(0, min(100, score))
