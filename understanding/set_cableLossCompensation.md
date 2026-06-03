Here's the exact request body, straight from your schema. There are **two valid shapes** of the `payload`.

## MQTT request body

### Shape 1 — Per antenna ("Each")
Set different values for each read point (1–8):
```json
{
  "command": "set_cableLossCompensation",
  "command_id": "abcd1324",
  "payload": {
    "1": { "cableLossPerHundredFt": 0,  "cableLength": 5  },
    "2": { "cableLossPerHundredFt": 10, "cableLength": 15 },
    "3": { "cableLossPerHundredFt": 20, "cableLength": 25 },
    "4": { "cableLossPerHundredFt": 30, "cableLength": 35 }
  }
}
```

### Shape 2 — Same for all antennas ("All")
One value applied to every read point:
```json
{
  "command": "set_cableLossCompensation",
  "command_id": "abcd1324",
  "payload": {
    "cableLength": 0,
    "cableLossPerHundredFt": 0
  }
}
```

## Required fields
From the schema (`"required": ["command", "command_id", "payload"]`):

| Field | Required | Value |
|-------|:---:|-------|
| `command` | ✅ | must be exactly `"set_cableLossCompensation"` |
| `command_id` | ✅ | any unique string (echoed back in the response) |
| `payload` | ✅ | one of the two shapes above |

Inside each read point, both `cableLength` and `cableLossPerHundredFt` are required (minimum `0`).

---

## REST equivalent

Same data, sent as the HTTP body:

```text
PUT /cloud/cableLossCompensation
Authorization: Bearer <token>
Content-Type: application/json
```
```json
{
  "1": { "cableLossPerHundredFt": 0,  "cableLength": 5  },
  "2": { "cableLossPerHundredFt": 10, "cableLength": 15 }
}
```

> Note: in REST, the `command` / `command_id` wrapper isn't needed — the path (`/cloud/cableLossCompensation`) and method (`PUT`) identify the operation. You send just the `payload` content as the body.

---

**Tip:** use a unique `command_id` each time (e.g. `abcd1324`) so you can match the reader's response back to this exact request. After sending, call `get_cableLossCompensation` to confirm the new values were applied.