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

def remove_kubernetes_extensions(data):
    # TODO Some of the x-kubernetes labels are necessary
    if isinstance(data, dict):
        data.pop('description', None)
        data.pop('default', None)
        return {k: remove_kubernetes_extensions(v) for k, v in data.items() if not k.startswith('x-kubernetes-')}
    elif isinstance(data, list):
        return [remove_kubernetes_extensions(v) for v in data]
    else:
        return data

def flatten_allOf(data):
    if isinstance(data, dict):
        if 'allOf' in data:
            merged_dict = {}
            for d in data['allOf']:
                merged_dict = deep_merge(merged_dict, d)
            data.pop('allOf')
            data = deep_merge(data, merged_dict)
        if 'oneOf' in data:
            data['x-kubernetes-int-or-string'] = True
            data['type'] = 'string'
            data.pop('oneOf')
        for k, v in data.items():
            data[k] = flatten_allOf(v)
    elif isinstance(data, list):
        for i in range(len(data)):
            data[i] = flatten_allOf(data[i])
    return data

with open("out/openapi.yaml", 'r') as yaml_in, open("deployment-schemav2.yaml", "w") as yaml_out:
    component = "io.k8s.api.apps.v1.Deployment"
    data = yaml.safe_load(yaml_in)
    if not isinstance(data, dict):
        print("Error: data is not a dictionary")
    data = {'components':
                {'schemas': data['components']['schemas']}
            }
    component_data = data['components']['schemas'][component]
    data = jsonref.JsonRef.replace_refs(data)
    data = data['components']['schemas'][component]
    data['properties']['kind'] = {'type': 'string'}
    data = remove_kubernetes_extensions(data)
    data = flatten_allOf(data)
    data = deepcopy(data)
    yaml.dump(data, yaml_out)