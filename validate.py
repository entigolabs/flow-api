import yaml
from openapi_schema_validator import validate, OAS31Validator

with open('webapp-spec.yaml', 'r') as spec_file:
    spec = yaml.safe_load(spec_file)

with open('webapp-wl.yaml', 'r') as webapp_file:
    object = yaml.safe_load(webapp_file)

validate(object, spec['components']['schemas']['webapp'])