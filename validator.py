def validate(service, device):

    src = service['source']
    dst = service['destination']

    # Node check
    if src not in device['nodes'] or dst not in device['nodes']:
        return False, "Invalid nodes"

    # Duplicate service check
    for svc in device['services']:
        if svc['source'] == src and svc['destination'] == dst:
            return False, "Service already exists"

    # Port check
    if device['nodes'][src]['ports']["1"] != "free":
        return False, "Source port not free"

    if device['nodes'][dst]['ports']["1"] != "free":
        return False, "Destination port not free"

    return True, "Validation Passed"
