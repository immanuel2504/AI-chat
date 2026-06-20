# get_networkInterfaces

## Response fields

| Field | Type | Description |
|---|---|---|
| `availableNetworkInterfaces` | array[string] | List of available network interface names. The returned interfaces may vary depending on the device model and configuration. |

### Supported values

| Value | Description |
|---|---|
| `eth0` | Ethernet network interface |
| `mlan0` | Wi-Fi client interface |
| `bnep0` | Bluetooth network interface |
| `uap0` | Wi-Fi Access Point interface |
| `wan0` | WAN/Internet-facing interface |

## MQTT request

```json
{
  "command": "get_networkInterfaces",
  "command_id": "a12cb345654",
  "payload": {}
}
```

## REST

```text
GET /cloud/networkInterfaces
```

Same `availableNetworkInterfaces` array in the response body (no MQTT wrapper).
