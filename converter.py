import jsonref
from copy import deepcopy
import yaml

with open("example.yaml", 'r') as yaml_in, open("example-out2.yaml", "w") as yaml_out:
    data = yaml.safe_load(yaml_in)
    if isinstance(data, dict):
        data = jsonref.JsonRef.replace_refs(data)
    else:
        print("Error: data is not a dictionary")
    data = data['components']['schemas']['Workload']
    data = deepcopy(data)
    yaml.dump(data, yaml_out)