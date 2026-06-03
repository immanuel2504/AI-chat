# set_region — how to set the reader region

`set_region` declares the country/regulatory standard so the reader transmits only on legal frequencies and power. On many readers this is a one-time commissioning step and must be done **before** `start` will work.

## Required fields

| Field | Required | What it is | Where to get the value |
|-------|:---:|------------|------------------------|
| `country` | yes | Country/region name | from `get_SupportedRegionList` |
| `standardname` | yes | The exact regulatory standard for that country | from `get_SupportedStandardlist` |

## REST request body — `PUT /cloud/region`

```
PUT /cloud/region
Authorization: Bearer <token>
Content-Type: application/json
```
```json
{
  "country": "Canada",
  "standardname": "CANADA_FCC_15"
}
```

## MQTT request body — `set_region`

```json
{
  "command": "set_region",
  "command_id": "region-001",
  "payload": {
    "country": "Canada",
    "standardname": "CANADA_FCC_15"
  }
}
```

> Note: Zebra has not published the official MQTT request/response schema for `set_region` yet
> (`Missing in Command Schema` / `Missing in Response Schema`). The field names above come from the
> authoritative REST definition in `FX90.yaml`. Confirm the exact MQTT `payload` shape when Zebra publishes it.

## Correct sequence

1. `get_SupportedRegionList` -> valid `country` names.
2. `get_SupportedStandardlist` -> valid `standardname` for that country.
3. `set_region` -> send `country` + `standardname`.
4. `get_region` -> confirm it applied (region, regulatoryStandard, channelData, power limits).

## Key points

- Use **exact values from the supported lists** — guessed/unsupported values are rejected.
- REST: send just the object as the body (no `command`/`command_id`; the path + `PUT` identify it).
- MQTT: wrap in the `command` / `command_id` / `payload` envelope with a unique `command_id`.
- Usually a one-time commissioning step; on many readers it must be done before `start`.
