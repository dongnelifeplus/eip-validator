from tools.validator.rules.always_pass import AlwaysPassRule
from tools.validator.rules.required_fields import RequiredFieldsRule
from tools.validator.rules.version_rule import VersionRule
from tools.validator.rules.status_rule import StatusRule
from tools.validator.rules.metadata_rule import MetadataRule
from tools.validator.rules.timestamp_rule import TimestampRule

BUILTIN_RULES = [
    AlwaysPassRule,
    RequiredFieldsRule,
    VersionRule,
    StatusRule,
    MetadataRule,
    TimestampRule,
]

def load_builtin_rules(registry):

    for rule in BUILTIN_RULES:
        registry.register(rule())
