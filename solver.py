import numpy as np
import sympy as sp

def parse_expression(expression_str):
    """
    Parses a user string into a SymPy expression and a Python callable.
    Supports: + - * / ^ log10 sqrt
    """
    # 1. Sanitize input: replace ^ with ** for Python syntax
    clean_str = expression_str.replace('^', '**')
    
    # 2. Define the symbol
    x = sp.symbols('x')
    
    # 3. Create a mapping for allowed mathematical functions
    transformations = (sp.parsing.sympy_parser.standard_transformations + 
                       (sp.parsing.sympy_parser.implicit_multiplication_application,))
    
    local_dict = {
        'log10': sp.log, # SymPy's log is natural, but we map for parsing context if needed
                         # Actually, standard log10 in numpy is log10. 
                         # For sympy we can use log(x, 10).
        'sqrt': sp.sqrt
    }

    try:
        # Convert string to symbolic expression
        # We manually handle log10 to ensure base 10 symbolic representation
        if 'log10' in clean_str:
            clean_str = clean_str.replace('log10(', 'log(10, ') # This is a hacky fix, better handled in lambda
            
        expr = sp.sympify(clean_str, locals=local_dict)
        
        # Create a numpy-compatible function for plotting
        # modules='numpy' ensures sqrt/log10 map to numpy functions
        func = sp.lambdify(x, expr, modules=['numpy'])
        return expr, func
    except Exception as e:
        raise ValueError(f"Invalid Syntax: {e}")

def find_intersections(expr1, expr2):
    """
    Solves expr1 = expr2 for x. Returns real solutions.
    """
    x = sp.symbols('x')
    equation = sp.Eq(expr1, expr2)
    
    try:
        # Solve for x
        solutions = sp.solve(equation, x)
        
        # Filter for real numbers only (no complex numbers)
        real_solutions = []
        for sol in solutions:
            if sol.is_real:
                real_solutions.append(float(sol.evalf()))
        return real_solutions
    except Exception:
        return []