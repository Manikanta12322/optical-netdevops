def provision(service, device):

    src = service['source']
    dst = service['destination']

    # Allocate ports
    device['nodes'][src]['ports']["1"] = "used"
    device['nodes'][dst]['ports']["1"] = "used"

    new_service = {
        "source": src,
        "destination": dst,
        "bandwidth": service['bandwidth'],
        "status": "active"
    }

    device['services'].append(new_service)

    return device
