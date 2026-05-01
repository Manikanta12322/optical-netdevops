from util import load_yaml, load_json, save_json
from validator import validate
from provisioner import provision

# Load data
data = load_yaml('service.yaml')
service = data['service']

device = load_json('device_config.json')

# Validate
valid, message = validate(service, device)

if not valid:
    print(f" {message}")
    exit()

# Provision
device = provision(service, device)

# Save
save_json('device_config.json', device)

print(" Service Provisioned Successfully")
