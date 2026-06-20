# GET /cloud/networkInterfaces

MQTT equivalent: `get_networkInterfaces`

Lists available network interface names on the reader. Does not return IP addresses or link status — use `GET /cloud/network` for that.

## Request

```http
GET /cloud/networkInterfaces
Authorization: Bearer <token>
```

No request body.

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

## Example response (HTTP 200)

```json
{
  "availableNetworkInterfaces": [
    "eth0",
    "mlan0",
    "bnep0",
    "uap0",
    "wan0"
  ]
}
```
