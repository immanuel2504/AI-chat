# MQTT Management Events

Asynchronous JSON messages the reader **publishes** to configured endpoints (`managementEventConfig` in reader configuration). Source: `Management Events.json`.

Envelope schema: `schemas/events/async-events.json` (`type`, `timestamp`, `component`, `eventNum`, `data`).

## Asynchronous Management Events

Asynchronous Management Events

- **Schema:** `schemas/events/async-events.json`
- **Status:** synced
- **Payload types (`data`):** `heartbeat`, `firmwareUpdateProgress`, `gpi`, `gpo`, `error`, `warning`, `userapp_event`

## Heartbeat Event

Heartbeat Event

- **Schema:** `schemas/events/heartbeat.json`
- **Status:** synced

## Firmware Update Progress Event

current firmware update progress

- **Schema:** `schemas/events/firmwareUpdateProgress.json`
- **Status:** synced

## GPI Event

GPI Event

- **Schema:** `schemas/events/gpi.json`
- **Status:** synced

## GPO Event

GPO Event

- **Schema:** `schemas/events/gpo.json`
- **Status:** synced

## Error Event

Error messages:  Reader Gateway:  cpu:     CPU utilization @ %d%  ram:     RAM utilization @ %d%  flash:     FLASH utilization @ %d%  ntp:     NTP synchronization failed offset %f and reach %d  reader_gateway:     zmq polling failed in %s: %d     data endpoint disconnected %s (when data path is configured different from cmd/rsp)     data retention queue full (when data path is configured different from cmd/rsp)  Radio Control:  Antennas:     Antenna Disconnected on Port %d     Antenna Reconnected on Port %d  Database:      Failed to stop NGE before resetting database (%d)     Failed to reset database while resetting database (%d)     Failed to restart NGE while resetting database (%d)     Database full, resetting database  Temperature:         Ambient Temperature Critical @ %d C     PA Temperature Critical @ %d C  Radio Failures:     Tx (PA) Failure on Port %d     NGE Stopped due to error: %s     NGE Error: %s  NGE API:     Error parsing tag info packet  radio_control:     zmq polling error failed in radio.cpp: %s

- **Schema:** `schemas/events/error.json`
- **Status:** synced

## Warning Event

Warning messages:  Reader Gateway:  cpu:     CPU utilization @ %d%  ram:     RAM utilization @ %d%  flash:     FLASH utilization @ %d%  ntp:     NTP synchronization failed offset %f and reach %d  reader_gateway:     (not defined yet)  Radio:  Temperature:     Ambient Temperature High @ %d C     PA Temperature High @ %d C  Database:     Database warning: %d%% full. Will reset at %s (or earlier)     Resetting database  NGE API:     API Error: 0x%08x

- **Schema:** `schemas/events/warning.json`
- **Status:** synced

## Userapp Event

Asynchronous custom Events from userapps

- **Schema:** `schemas/events/userapp_event.json`
- **Status:** synced

