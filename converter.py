import jsonref
from copy import deepcopy
import yaml

def deep_merge(d1, d2):
    for k, v in d2.items():
        if isinstance(v, dict) and k in d1 and isinstance(d1[k], dict):
            deep_merge(d1[k], v)
        elif isinstance(v, list) and k in d1 and isinstance(d1[k], list):
            d1[k] += v
        else:
            d1[k] = v
    return d1

with open("openapi/workloads-spec.yaml", 'r') as yaml_in, open("cronjob-schema.yaml", "w") as yaml_out:
    component = "Workload"
    kind = "CronJob"
    data = yaml.safe_load(yaml_in)
    if not isinstance(data, dict):
        print("Error: data is not a dictionary")
    data = {'components':
                {'schemas': data['components']['schemas']}
    }
    component_data = data['components']['schemas'][component]
    if component_data['properties']['spec'].get('discriminator') is not None:
        component_data['properties']['spec'] = {'$ref': component_data['properties']['spec']['discriminator']['mapping'][kind]}
    data = jsonref.JsonRef.replace_refs(data)
    data = data['components']['schemas'][component]
    data['properties']['kind'] = {'type': 'string'}
    if data['properties']['spec'].get('allOf'):
        merged_dict = {}
        for d in data['properties']['spec']['allOf']:
            merged_dict = deep_merge(merged_dict, d)
        data['properties']['spec'] = merged_dict
    data = deepcopy(data)
    yaml.dump(data, yaml_out)