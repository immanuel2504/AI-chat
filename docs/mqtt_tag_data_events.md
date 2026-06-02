# MQTT Tag Data Events

RFID **tag read** payloads the reader publishes to data endpoints (MQTT, HTTP, WebSocket, etc.). Source: `Tag Data Events.json`.

Envelope schema: `schemas/tag-events/tagDataEvents.json` (`type`, `timestamp`, `data`).

## Tag Data Events

Tag Data Events

- **Schema:** `schemas/tag-events/tagDataEvents.json`
- **Status:** synced
- **Payload types (`data`):** `mode_tag_data_events`, `directionality_tag_data_events`

## Tag Data Events

Tag Data Events

- **Schema:** `schemas/tag-events/mode_tag_data_events.json`
- **Status:** synced

## directionalityTagDataEvents

directionality Tag data events

- **Schema:** `schemas/tag-events/directionality_tag_data_events.json`
- **Status:** synced

## locationHistory

An array of zones traversed. Only available in the "TIMED_OUT" state and when report_zone_history is enabled. Each entry of the array is an array with 2 values - the timestamp (UNIX millisecond timestamp) and zone number.

- **Schema:** `schemas/tag-events/zoneHistory.json`
- **Status:** synced

## locationHistory

An array of locations. Only available in the "TIMED_OUT" state when report_location_history is enabeld. Each entry of the array is an array with 3 values - the timestamp (UNIX millisecond timestamp) and the x and y location

- **Schema:** `schemas/tag-events/locationHistory.json`
- **Status:** synced

