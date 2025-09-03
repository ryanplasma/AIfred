import ast

class Calculator(ast.NodeVisitor):
    def visit_Expression(self, node):
        return self.visit(node.body)

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        elif isinstance(node.op, ast.Sub):
            return left - right
        elif isinstance(node.op, ast.Mult):
            return left * right
        elif isinstance(node.op, ast.Div):
            return left / right

    def visit_Num(self, node):
        return node.n

def calculate(expression):
    tree = ast.parse(expression)
    calc = Calculator()
    return calc.visit(tree.body[0])

expression = '3 + 7 * 2'
result = calculate(expression)
print(result)