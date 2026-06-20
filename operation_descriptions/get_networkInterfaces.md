# get_networkInterfaces

Lists available network interface names on the reader. Does not return IP addresses or link status — use `get_network` for that.

| Property | Value |
|---|---|
| REST | `GET /cloud/networkInterfaces` |
| MQTT request | `command`, `command_id`, `payload: {}` |
| Related | `get_network`, `set_network` |

## MQTT request

```json
{
  "command": "get_networkInterfaces",
  "command_id": "a12cb345654",
  "payload": {}
}
```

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

## MQTT success response

```json
{
  "command": "get_networkInterfaces",
  "command_id": "a12cb345654",
  "response": "success",
  "payload": {
    "availableNetworkInterfaces": ["eth0", "mlan0", "bnep0", "uap0", "wan0"]
  }
}
```

## REST response (HTTP 200)

```json
{
  "availableNetworkInterfaces": ["eth0", "mlan0", "bnep0", "uap0", "wan0"]
}
```
