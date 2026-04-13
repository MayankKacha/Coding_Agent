class Calculator:
    """
    A simple calculator that evaluates mathematical expressions without using eval.
    Supports +, -, *, /, parentheses, and integer/float numbers.
    """

    def evaluate(self, expression: str) -> float:
        """
        Evaluates a mathematical expression and returns the result.
        Only supports +, -, *, /, parentheses, and numbers.
        Raises ValueError for invalid expressions.
        """
        tokens = self._tokenize(expression.replace(" ", ""))
        try:
            value, remaining = self._parse_expression(tokens)
            if remaining:
                raise ValueError("Unexpected characters at end of expression")
            return value
        except Exception as e:
            raise ValueError(f"Invalid expression: {expression}") from e

    def _tokenize(self, expr):
        """
        Converts the input string into a list of tokens (numbers, operators, parentheses).
        Handles unary plus/minus.
        """
        tokens = []
        i = 0
        while i < len(expr):
            if expr[i] in "*/()":
                tokens.append(expr[i])
                i += 1
            elif expr[i] == "+" or expr[i] == "-":
                if (i == 0 or (tokens and tokens[-1] in "(+-*/")) and (
                    i + 1 < len(expr) and (expr[i + 1].isdigit() or expr[i + 1] == ".")
                ):
                    num_str = expr[i]
                    i += 1
                    dot_count = 0
                    while i < len(expr) and (expr[i].isdigit() or expr[i] == "."):
                        if expr[i] == ".":
                            dot_count += 1
                            if dot_count > 1:
                                raise ValueError(
                                    "Invalid number format: multiple decimal points in a number"
                                )
                        num_str += expr[i]
                        i += 1
                    tokens.append(num_str)
                else:
                    # tokens.append(expr[i])
                    i += 1
            elif expr[i].isdigit() or expr[i] == ".":
                num_str = ""
                dot_count = 0
                while i < len(expr) and (expr[i].isdigit() or expr[i] == "."):
                    if expr[i] == ".":
                        dot_count += 1
                        if dot_count > 1:
                            raise ValueError(
                                "Invalid number format: multiple decimal points in a number"
                            )
                    num_str += expr[i]
                    i += 1
                if not num_str:
                    raise ValueError(f"Invalid number format: lone decimal point")
                tokens.append(num_str)
            else:
                raise ValueError(f"Invalid character: {expr[i]}")
        return tokens

    def _parse_expression(self, tokens):
        """
        Parses and evaluates an expression (handles + and -).
        Returns (value, remaining_tokens)
        """
        value, tokens = self._parse_term(tokens)
        while tokens and tokens[0] in ("+", "-"):
            op = tokens[0]
            next_value, tokens = self._parse_term(tokens[1:])
            if op == "+":
                value += next_value
            else:
                value -= next_value
        return value, tokens

    def _parse_term(self, tokens):
        """
        Parses and evaluates a term (handles * and /).
        Returns (value, remaining_tokens)
        """
        value, tokens = self._parse_factor(tokens)
        while tokens and tokens[0] in ("*", "/"):
            op = tokens[0]
            next_value, tokens = self._parse_factor(tokens[1:])
            if op == "*":
                value *= next_value
            else:
                if next_value == 0:
                    raise ValueError("Division by zero")
                value /= next_value
        return value, tokens

    def _parse_factor(self, tokens):
        """
        Parses and evaluates a factor (number or parenthesized expression).
        Returns (value, remaining_tokens)
        """
        if not tokens:
            raise ValueError("Unexpected end of expression")
        token = tokens[0]
        if token == "(":
            value, tokens = self._parse_expression(tokens[1:])
            if not tokens or tokens[0] != ")":
                raise ValueError("Missing closing parenthesis")
            return value, tokens[1:]
        else:
            try:
                value = float(token)
                return value, tokens[1:]
            except ValueError:
                raise ValueError(f"Invalid number or unexpected token: {token}")
