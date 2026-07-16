class RuleRegistry:
    def __init__(self):
        self.rules = []

    def register(self, rule):
        self.rules.append(rule)

    def get_rules(self):
        return self.rules

    def count(self):
        return len(self.rules)
