# Master Command List (Grouped)

Grouped by your categories, with existence checks against `Command Schemas.json` and `Response Schemas.json`.

## Login

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 52 | Missing in Schema | --- | No | No | localrest_login | GET | /cloud/localRestLogin | Reader Login |

## System

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 1 | Synced | get_version | Yes | Yes | get_version | GET | /cloud/version | Retrieves reader component version |
| 2 | Synced | get_status | Yes | Yes | get_status | GET | /cloud/status | Retrieves reader operational statistics |
| 3 | Synced | reboot | Yes | Yes | reboot | PUT | /cloud/reboot | Restarts reader |
| 6 | Synced | get_readerCapabilites | Yes | Yes | get_readerCapabilities | GET | /cloud/readerCapabilities | Retrieves the Reader Capabilities |
| 9 | Synced | get_config | Yes | Yes | get_config | GET | /cloud/config | Retrieves reader configuration |
| 10 | Synced | set_config | Yes | Yes | set_config | PUT | /cloud/config | Updates reader configuration |
| 13 | Synced | set_importCloudConfig | Yes | Yes | set_importCloudConfig | PUT | /cloud/cloudConfig | Import cloud endpoint configuration |
| 30 | Synced | set_cableLossCompensation | Yes | Yes | set_cableLossCompensation | PUT | /cloud/cableLossCompensation | Sets the cable loss compensation |
| 31 | Synced | get_cableLossCompensation | Yes | Yes | get_cableLossCompensation | GET | /cloud/cableLossCompensation | Retrieves the cable loss compensation |
| 56 | Missing in Schema | --- | No | No | set_passthru | PUT | /cloud/pass-through | Pass-through command |
| 59 | Missing in Schema | --- | No | No | set_password | PUT | /cloud/updatePassword | Changes the password on the reader |

## Network

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 11 | Synced | get_network | Yes | Yes | get_network | GET | /cloud/network | Retrieves reader network config |
| 12 | Synced | set_network | Yes | Yes | set_network | PUT | /cloud/network | Updates reader network config |
| 14 | Synced | get_hostname | Yes | Yes | get_hostName | GET | /cloud/hostName | Retrieves reader hostname |
| 15 | Synced | set_hostname | Yes | Yes | set_hostName | PUT | /cloud/hostName | Sets reader hostname |
| 60 | Missing in Schema | --- | No | No | get_availableWifiNetworks | GET | /cloud/wifiNetworks | Retrieves available Wi-Fi networks |
| 61 | Missing in Schema | --- | No | No | get_networkInterfaces | GET | /cloud/networkInterfaces | Retrieves network interfaces |
| 62 | Missing in Schema | --- | No | No | get_readPoints | GET | /cloud/readPoints | Gets the read points on the reader |
| 63 | Missing in Schema | --- | No | No | get_gpsCoordinates | GET | /cloud/readerLocation | Gets the GPS coordinates |
| 64 | Missing in Schema | --- | No | No | get_eSimConfig | GET | /cloud/eSimConfig | Gets the eSIM configuration |
| 65 | Missing in Schema | --- | No | No | set_eSimConfig | PUT | /cloud/eSimConfig | Sets the eSIM configuration |
| 74 | Missing in API | set_nameAndDescription | Yes | Yes | --- | --- | --- | Set name and description of the reader |
| 75 | Missing in API | get_nameAndDescription | Yes | Yes | --- | --- | --- | Get name and description of the reader |

## Control

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 4 | Synced | get_mode | Yes | Yes | get_mode | GET | /cloud/mode | Retrieves the operating mode |
| 5 | Synced | set_mode | Yes | Yes | set_mode | PUT | /cloud/mode | Updates the reader's operating mode |
| 28 | Synced | start | Yes | Yes | start | PUT | /cloud/start | Start RFID Inventory or BLE scan |
| 29 | Synced | stop | Yes | Yes | stop | PUT | /cloud/stop | Stop RFID Inventory or BLE scan |
| 57 | Missing in Schema | --- | No | No | get_preSelection | GET | /cloud/preSelection | Returns rxSawFilter status |
| 58 | Missing in Schema | --- | No | No | set_preSelection | PUT | /cloud/preSelection | Enables or disables the rxSawFilter |

## Region

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 25 | Synced | get_region | Yes | Yes | get_region | GET | /cloud/region | Retrieves reader region information |
| 26 | Synced | get_SupportedRegionList | Yes | Yes | get_SupportedRegionList | GET | /cloud/supportedRegionList | Retrieves the supported region list |
| 27 | Synced | get_SupportedStandardlist | Yes | Yes | get_SupportedStandardList | GET | /cloud/supportedStandardList | Retrieves the standard channels |
| 55 | Missing in Schema | --- | No | No | set_region | PUT | /cloud/region | Update region information |

## Gpio

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 22 | Synced | get_gpostatus | Yes | Yes | get_gpoStatus | GET | /cloud/gpo | Retrieves the GPO status |
| 23 | Synced | set_gpo | Yes | Yes | set_gpo | PUT | /cloud/gpo | Updates GPO port state |
| 24 | Synced | get_gpi_status | Yes | Yes | get_gpiStatus | GET | /cloud/gpi | Get GPI Status |

## App-led

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 20 | Synced | get_appled | Yes | Yes | get_appled | GET | /cloud/app-led | Retrieves application LED state |
| 21 | Synced | set_appled | Yes | Yes | set_appled | PUT | /cloud/app-led | Updates application LED state |

## Stack-led

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 53 | Missing in Schema | --- | No | No | get_stackled | GET | /cloud/stack-led | Retrieves stack LED state |
| 54 | Missing in Schema | --- | No | No | set_stackled | PUT | /cloud/stack-led | Updates stack LED state |

## Logs

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 32 | Synced | get_logs | Yes | Yes | get_logs | GET | /cloud/logs | Log Configuration |
| 33 | Synced | set_logs | Yes | Yes | set_logs | PUT | /cloud/logs | Configures the logs |
| 34 | Synced | get_logs_syslog | Yes | Yes | get_logs_syslog | GET | /cloud/logs/syslog | Retrieve Syslog |
| 35 | Synced | del_syslogs | Yes | Yes | del_logs_syslog | DELETE | /cloud/logs/syslog | Purge Syslog |
| 36 | Synced | get_radio_pkt_logs | Yes | Yes | get_logs_radioPacketLog | GET | /cloud/logs/radioPacketLog | Retrieve radioPacketLog |
| 37 | Synced | del_radio_pkt_logs | Yes | Yes | del_logs_radioPacketLog | DELETE | /cloud/logs/radioPacketLog | Purge radioPacketLog |
| 38 | Synced | get_rg_error_logs | Yes | Yes | get_logs_rgErrorLog | GET | /cloud/logs/RgErrorLog | Retrieve RgErrorLog |
| 39 | Synced | get_rg_warn_logs | Yes | Yes | get_logs_rgWarningLog | GET | /cloud/logs/RgWarningLog | Retrieve RgWarningLog |
| 40 | Synced | get_rc_log | Yes | Yes | get_logs_rcLog | GET | /cloud/logs/RcLog | Retrieve RcInfoLog |

## Date&Time

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 16 | Synced | get_timeZone | Yes | Yes | get_timeZone | GET | /cloud/timeZone | Retrieves the reader timezone |
| 17 | Synced | set_timeZone | Yes | Yes | set_timeZone | PUT | /cloud/timeZone | Sets the timezone |
| 18 | Synced | get_ntpServer | Yes | Yes | get_ntpServer | GET | /cloud/ntpServer | Retrieve the NTP server |
| 19 | Synced | set_ntpServer | Yes | Yes | set_ntpServer | PUT | /cloud/ntpServer | Set NTP server |

## Certificate

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 48 | Synced | get_certs | Yes | Yes | get_certificates | GET | /cloud/certificates | Retrieve certificate details |
| 49 | Synced | del_certs | Yes | Yes | del_certificate | DELETE | /cloud/certificates/{certname} | Delete certificate |
| 50 | Synced | set_update_cert | Yes | Yes | set_updateCertificate | PUT | /cloud/certificates | Install certificate |
| 51 | Synced | refresh-cert | Yes | Yes | set_refreshCertificate | PUT | /cloud/certificates/{certname} | Refresh certificate |
| 71 | Missing in API | set_installCACertificate | Yes | Yes | --- | --- | --- | Install CA Certificate |
| 72 | Missing in API | get_CACertificates | Yes | No | --- | --- | --- | List Installed CA Certificates |
| 73 | Missing in API | del_CACertificate | Yes | Yes | --- | --- | --- | Delete CA Certificate |

## Firmware

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 7 | Synced | set_os | Yes | Yes | set_os | PUT | /cloud/os | Updates OS software on device |
| 8 | Synced | revertback | Yes | Yes | set_revertbackOS | PUT | /cloud/revertbackOS | Revert to previous OS version |

## userapp

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 41 | Synced | get_user_apps | Yes | Yes | get_userapps | GET | /cloud/apps | List user applications |
| 42 | Synced | install_user_app | Yes | Yes | set_installUserapp | PUT | /cloud/apps/install | Install user application |
| 43 | Synced | uninstall-user-app | Yes | Yes | set_uninstallUserapp | PUT | /cloud/apps/{appname}/uninstall | Uninstall User Application |
| 44 | Synced | start_user_app | Yes | Yes | set_startUserapp | PUT | /cloud/apps/{appname}/start | Start user application |
| 45 | Synced | stop_user_app | Yes | Yes | set_stopUserapp | PUT | /cloud/apps/{appname}/stop | Stop user application |
| 46 | Synced | autostart_user_app | Yes | Yes | set_autostartUserapp | PUT | /cloud/apps/{appname}/autostart | Autostart user application |
| 47 | Synced | set_req_usr_app | Yes | Yes | set_reqToUserapp | PUT | /cloud/apps/{appname}/pass-through | Send Request to Userapp |
| 66 | Missing in Schema | --- | No | No | set_dataToRG | PUT | /cloud/setdataToRG | Set Data to RG |

## ImpinjGen2X

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 67 | Missing in Schema | --- | No | No | get_impinjGen2X | GET | /cloud/impinjGen2X | Get Impinj Gen2X configuration |
| 68 | Missing in Schema | --- | No | No | set_impinjGen2X | PUT | /cloud/impinjGen2X | Set Impinj Gen2X configuration |

## Ble

| No. | Status | Schema List Name | In Command Schemas.json | In Response Schemas.json | API List Name | Method | Path | Description |
|---:|---|---|---|---|---|---|---|---|
| 69 | Missing in Schema | --- | No | No | set_bleConfig | PUT | /cloud/ble-config | Set BLE configuration |
| 70 | Missing in Schema | --- | No | No | get_bleConfig | GET | /cloud/ble-config | Get BLE configuration |

