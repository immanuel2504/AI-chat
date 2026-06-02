# MQTT API by Category

Organized as **Category -> Command -> Request Schema -> Response Schema**. Generated from `Command Schemas.json` and `Response Schemas.json`; categories come from the Master Command List (the source of truth).

## Login

- **localrest_login** — Reader Login
  - Request Schema: `schemas/commands/login/localrest_login.json`
  - Response Schema: `schemas/response/login/localrest_login_response.json`
  - Status: Missing in Command & Response Schema

## System

- **get_version** — Retrieves reader component version
  - Request Schema: `schemas/commands/system/get_version.json`
  - Response Schema: `schemas/response/system/get_version_response.json`
  - Status: Synced
- **get_status** — Retrieves reader operational statistics
  - Request Schema: `schemas/commands/system/get_status.json`
  - Response Schema: `schemas/response/system/get_status_response.json`
  - Status: Synced
- **reboot** — Restarts reader
  - Request Schema: `schemas/commands/system/reboot.json`
  - Response Schema: `schemas/response/system/reboot_response.json`
  - Status: Synced
- **get_readerCapabilites** — Retrieves the Reader Capabilities
  - Request Schema: `schemas/commands/system/get_readerCapabilites.json`
  - Response Schema: `schemas/response/system/get_readerCapabilites_response.json`
  - Status: Synced
- **get_config** — Retrieves reader configuration
  - Request Schema: `schemas/commands/system/get_config.json`
  - Response Schema: `schemas/response/system/get_config_response.json`
  - Status: Synced
- **set_config** — Updates reader configuration
  - Request Schema: `schemas/commands/system/set_config.json`
  - Response Schema: `schemas/response/system/set_config_response.json`
  - Status: Synced
- **set_importCloudConfig** — Import cloud endpoint configuration
  - Request Schema: `schemas/commands/system/set_importCloudConfig.json`
  - Response Schema: `schemas/response/system/set_importCloudConfig_response.json`
  - Status: Synced
- **set_cableLossCompensation** — Sets the cable loss compensation
  - Request Schema: `schemas/commands/system/set_cableLossCompensation.json`
  - Response Schema: `schemas/response/system/set_cableLossCompensation_response.json`
  - Status: Synced
- **get_cableLossCompensation** — Retrieves the cable loss compensation
  - Request Schema: `schemas/commands/system/get_cableLossCompensation.json`
  - Response Schema: `schemas/response/system/get_cableLossCompensation_response.json`
  - Status: Synced
- **set_passthru** — Pass-through command
  - Request Schema: `schemas/commands/system/set_passthru.json`
  - Response Schema: `schemas/response/system/set_passthru_response.json`
  - Status: Missing in Command & Response Schema
- **set_password** — Changes the password on the reader
  - Request Schema: `schemas/commands/system/set_password.json`
  - Response Schema: `schemas/response/system/set_password_response.json`
  - Status: Missing in Command & Response Schema

## Network

- **get_network** — Retrieves reader network config
  - Request Schema: `schemas/commands/network/get_network.json`
  - Response Schema: `schemas/response/network/get_network_response.json`
  - Status: Synced
- **set_network** — Updates reader network config
  - Request Schema: `schemas/commands/network/set_network.json`
  - Response Schema: `schemas/response/network/set_network_response.json`
  - Status: Synced
- **get_hostname** — Retrieves reader hostname
  - Request Schema: `schemas/commands/network/get_hostname.json`
  - Response Schema: `schemas/response/network/get_hostname_response.json`
  - Status: Synced
- **set_hostname** — Sets reader hostname
  - Request Schema: `schemas/commands/network/set_hostname.json`
  - Response Schema: `schemas/response/network/set_hostname_response.json`
  - Status: Synced
- **get_availableWifiNetworks** — Retrieves available Wi-Fi networks
  - Request Schema: `schemas/commands/network/get_availableWifiNetworks.json`
  - Response Schema: `schemas/response/network/get_availableWifiNetworks_response.json`
  - Status: Missing in Command & Response Schema
- **get_networkInterfaces** — Retrieves network interfaces
  - Request Schema: `schemas/commands/network/get_networkInterfaces.json`
  - Response Schema: `schemas/response/network/get_networkInterfaces_response.json`
  - Status: Missing in Command & Response Schema
- **get_readPoints** — Gets the read points on the reader
  - Request Schema: `schemas/commands/network/get_readPoints.json`
  - Response Schema: `schemas/response/network/get_readPoints_response.json`
  - Status: Missing in Command & Response Schema
- **get_gpsCoordinates** — Gets the GPS coordinates
  - Request Schema: `schemas/commands/network/get_gpsCoordinates.json`
  - Response Schema: `schemas/response/network/get_gpsCoordinates_response.json`
  - Status: Missing in Command & Response Schema
- **get_eSimConfig** — Gets the eSIM configuration
  - Request Schema: `schemas/commands/network/get_eSimConfig.json`
  - Response Schema: `schemas/response/network/get_eSimConfig_response.json`
  - Status: Missing in Command & Response Schema
- **set_eSimConfig** — Sets the eSIM configuration
  - Request Schema: `schemas/commands/network/set_eSimConfig.json`
  - Response Schema: `schemas/response/network/set_eSimConfig_response.json`
  - Status: Missing in Command & Response Schema
- **set_nameAndDescription** — Set name and description of the reader
  - Request Schema: `schemas/commands/network/set_nameAndDescription.json`
  - Response Schema: `schemas/response/network/set_nameAndDescription_response.json`
  - Status: Synced
- **get_nameAndDescription** — Get name and description of the reader
  - Request Schema: `schemas/commands/network/get_nameAndDescription.json`
  - Response Schema: `schemas/response/network/get_nameAndDescription_response.json`
  - Status: Synced

## Control

- **get_mode** — Retrieves the operating mode
  - Request Schema: `schemas/commands/control/get_mode.json`
  - Response Schema: `schemas/response/control/get_mode_response.json`
  - Status: Synced
- **set_mode** — Updates the reader's operating mode
  - Request Schema: `schemas/commands/control/set_mode.json`
  - Response Schema: `schemas/response/control/set_mode_response.json`
  - Status: Synced
- **start** — Start RFID Inventory or BLE scan
  - Request Schema: `schemas/commands/control/start.json`
  - Response Schema: `schemas/response/control/start_response.json`
  - Status: Synced
- **stop** — Stop RFID Inventory or BLE scan
  - Request Schema: `schemas/commands/control/stop.json`
  - Response Schema: `schemas/response/control/stop_response.json`
  - Status: Synced
- **get_preSelection** — Returns rxSawFilter status
  - Request Schema: `schemas/commands/control/get_preSelection.json`
  - Response Schema: `schemas/response/control/get_preSelection_response.json`
  - Status: Missing in Command & Response Schema
- **set_preSelection** — Enables or disables the rxSawFilter
  - Request Schema: `schemas/commands/control/set_preSelection.json`
  - Response Schema: `schemas/response/control/set_preSelection_response.json`
  - Status: Missing in Command & Response Schema

## Region

- **get_region** — Retrieves reader region information
  - Request Schema: `schemas/commands/region/get_region.json`
  - Response Schema: `schemas/response/region/get_region_response.json`
  - Status: Synced
- **get_SupportedRegionList** — Retrieves the supported region list
  - Request Schema: `schemas/commands/region/get_SupportedRegionList.json`
  - Response Schema: `schemas/response/region/get_SupportedRegionList_response.json`
  - Status: Synced
- **get_SupportedStandardlist** — Retrieves the standard channels
  - Request Schema: `schemas/commands/region/get_SupportedStandardlist.json`
  - Response Schema: `schemas/response/region/get_SupportedStandardlist_response.json`
  - Status: Synced
- **set_region** — Update region information
  - Request Schema: `schemas/commands/region/set_region.json`
  - Response Schema: `schemas/response/region/set_region_response.json`
  - Status: Missing in Command & Response Schema

## Gpio

- **get_gpostatus** — Retrieves the GPO status
  - Request Schema: `schemas/commands/gpio/get_gpostatus.json`
  - Response Schema: `schemas/response/gpio/get_gpostatus_response.json`
  - Status: Synced
- **set_gpo** — Updates GPO port state
  - Request Schema: `schemas/commands/gpio/set_gpo.json`
  - Response Schema: `schemas/response/gpio/set_gpo_response.json`
  - Status: Synced
- **get_gpi_status** — Get GPI Status
  - Request Schema: `schemas/commands/gpio/get_gpi_status.json`
  - Response Schema: `schemas/response/gpio/get_gpi_status_response.json`
  - Status: Synced

## App-led

- **get_appled** — Retrieves application LED state
  - Request Schema: `schemas/commands/app-led/get_appled.json`
  - Response Schema: `schemas/response/app-led/get_appled_response.json`
  - Status: Synced
- **set_appled** — Updates application LED state
  - Request Schema: `schemas/commands/app-led/set_appled.json`
  - Response Schema: `schemas/response/app-led/set_appled_response.json`
  - Status: Synced

## Stack-led

- **get_stackled** — Retrieves stack LED state
  - Request Schema: `schemas/commands/stack-led/get_stackled.json`
  - Response Schema: `schemas/response/stack-led/get_stackled_response.json`
  - Status: Missing in Command & Response Schema
- **set_stackled** — Updates stack LED state
  - Request Schema: `schemas/commands/stack-led/set_stackled.json`
  - Response Schema: `schemas/response/stack-led/set_stackled_response.json`
  - Status: Missing in Command & Response Schema

## Logs

- **get_logs** — Log Configuration
  - Request Schema: `schemas/commands/logs/get_logs.json`
  - Response Schema: `schemas/response/logs/get_logs_response.json`
  - Status: Synced
- **set_logs** — Configures the logs
  - Request Schema: `schemas/commands/logs/set_logs.json`
  - Response Schema: `schemas/response/logs/set_logs_response.json`
  - Status: Synced
- **get_logs_syslog** — Retrieve Syslog
  - Request Schema: `schemas/commands/logs/get_logs_syslog.json`
  - Response Schema: `schemas/response/logs/get_logs_syslog_response.json`
  - Status: Synced
- **del_syslogs** — Purge Syslog
  - Request Schema: `schemas/commands/logs/del_syslogs.json`
  - Response Schema: `schemas/response/logs/del_syslogs_response.json`
  - Status: Synced
- **get_radio_pkt_logs** — Retrieve radioPacketLog
  - Request Schema: `schemas/commands/logs/get_radio_pkt_logs.json`
  - Response Schema: `schemas/response/logs/get_radio_pkt_logs_response.json`
  - Status: Synced
- **del_radio_pkt_logs** — Purge radioPacketLog
  - Request Schema: `schemas/commands/logs/del_radio_pkt_logs.json`
  - Response Schema: `schemas/response/logs/del_radio_pkt_logs_response.json`
  - Status: Synced
- **get_rg_error_logs** — Retrieve RgErrorLog
  - Request Schema: `schemas/commands/logs/get_rg_error_logs.json`
  - Response Schema: `schemas/response/logs/get_rg_error_logs_response.json`
  - Status: Synced
- **get_rg_warn_logs** — Retrieve RgWarningLog
  - Request Schema: `schemas/commands/logs/get_rg_warn_logs.json`
  - Response Schema: `schemas/response/logs/get_rg_warn_logs_response.json`
  - Status: Synced
- **get_rc_log** — Retrieve RcInfoLog
  - Request Schema: `schemas/commands/logs/get_rc_log.json`
  - Response Schema: `schemas/response/logs/get_rc_log_response.json`
  - Status: Synced

## Date&Time

- **get_timeZone** — Retrieves the reader timezone
  - Request Schema: `schemas/commands/date-time/get_timeZone.json`
  - Response Schema: `schemas/response/date-time/get_timeZone_response.json`
  - Status: Synced
- **set_timeZone** — Sets the timezone
  - Request Schema: `schemas/commands/date-time/set_timeZone.json`
  - Response Schema: `schemas/response/date-time/set_timeZone_response.json`
  - Status: Synced
- **get_ntpServer** — Retrieve the NTP server
  - Request Schema: `schemas/commands/date-time/get_ntpServer.json`
  - Response Schema: `schemas/response/date-time/get_ntpServer_response.json`
  - Status: Synced
- **set_ntpServer** — Set NTP server
  - Request Schema: `schemas/commands/date-time/set_ntpServer.json`
  - Response Schema: `schemas/response/date-time/set_ntpServer_response.json`
  - Status: Synced

## Certificate

- **get_certs** — Retrieve certificate details
  - Request Schema: `schemas/commands/certificate/get_certs.json`
  - Response Schema: `schemas/response/certificate/get_certs_response.json`
  - Status: Synced
- **del_certs** — Delete certificate
  - Request Schema: `schemas/commands/certificate/del_certs.json`
  - Response Schema: `schemas/response/certificate/del_certs_response.json`
  - Status: Synced
- **set_update_cert** — Install certificate
  - Request Schema: `schemas/commands/certificate/set_update_cert.json`
  - Response Schema: `schemas/response/certificate/set_update_cert_response.json`
  - Status: Synced
- **refresh-cert** — Refresh certificate
  - Request Schema: `schemas/commands/certificate/refresh-cert.json`
  - Response Schema: `schemas/response/certificate/refresh-cert_response.json`
  - Status: Synced
- **set_installCACertificate** — Install CA Certificate
  - Request Schema: `schemas/commands/certificate/set_installCACertificate.json`
  - Response Schema: `schemas/response/certificate/set_installCACertificate_response.json`
  - Status: Synced
- **get_CACertificates** — List Installed CA Certificates
  - Request Schema: `schemas/commands/certificate/get_CACertificates.json`
  - Response Schema: `schemas/response/certificate/get_CACertificates_response.json`
  - Status: Missing in Response Schema
- **del_CACertificate** — Delete CA Certificate
  - Request Schema: `schemas/commands/certificate/del_CACertificate.json`
  - Response Schema: `schemas/response/certificate/del_CACertificate_response.json`
  - Status: Synced

## Firmware

- **set_os** — Updates OS software on device
  - Request Schema: `schemas/commands/firmware/set_os.json`
  - Response Schema: `schemas/response/firmware/set_os_response.json`
  - Status: Synced
- **revertback** — Revert to previous OS version
  - Request Schema: `schemas/commands/firmware/revertback.json`
  - Response Schema: `schemas/response/firmware/revertback_response.json`
  - Status: Synced

## userapp

- **get_user_apps** — List user applications
  - Request Schema: `schemas/commands/userapp/get_user_apps.json`
  - Response Schema: `schemas/response/userapp/get_user_apps_response.json`
  - Status: Synced
- **install_user_app** — Install user application
  - Request Schema: `schemas/commands/userapp/install_user_app.json`
  - Response Schema: `schemas/response/userapp/install_user_app_response.json`
  - Status: Synced
- **uninstall-user-app** — Uninstall User Application
  - Request Schema: `schemas/commands/userapp/uninstall-user-app.json`
  - Response Schema: `schemas/response/userapp/uninstall-user-app_response.json`
  - Status: Synced
- **start_user_app** — Start user application
  - Request Schema: `schemas/commands/userapp/start_user_app.json`
  - Response Schema: `schemas/response/userapp/start_user_app_response.json`
  - Status: Synced
- **stop_user_app** — Stop user application
  - Request Schema: `schemas/commands/userapp/stop_user_app.json`
  - Response Schema: `schemas/response/userapp/stop_user_app_response.json`
  - Status: Synced
- **autostart_user_app** — Autostart user application
  - Request Schema: `schemas/commands/userapp/autostart_user_app.json`
  - Response Schema: `schemas/response/userapp/autostart_user_app_response.json`
  - Status: Synced
- **set_req_usr_app** — Send Request to Userapp
  - Request Schema: `schemas/commands/userapp/set_req_usr_app.json`
  - Response Schema: `schemas/response/userapp/set_req_usr_app_response.json`
  - Status: Synced
- **set_dataToRG** — Set Data to RG
  - Request Schema: `schemas/commands/userapp/set_dataToRG.json`
  - Response Schema: `schemas/response/userapp/set_dataToRG_response.json`
  - Status: Missing in Command & Response Schema

## ImpinjGen2X

- **get_impinjGen2X** — Get Impinj Gen2X configuration
  - Request Schema: `schemas/commands/impinjgen2x/get_impinjGen2X.json`
  - Response Schema: `schemas/response/impinjgen2x/get_impinjGen2X_response.json`
  - Status: Missing in Command & Response Schema
- **set_impinjGen2X** — Set Impinj Gen2X configuration
  - Request Schema: `schemas/commands/impinjgen2x/set_impinjGen2X.json`
  - Response Schema: `schemas/response/impinjgen2x/set_impinjGen2X_response.json`
  - Status: Missing in Command & Response Schema

## Ble

- **set_bleConfig** — Set BLE configuration
  - Request Schema: `schemas/commands/ble/set_bleConfig.json`
  - Response Schema: `schemas/response/ble/set_bleConfig_response.json`
  - Status: Missing in Command & Response Schema
- **get_bleConfig** — Get BLE configuration
  - Request Schema: `schemas/commands/ble/get_bleConfig.json`
  - Response Schema: `schemas/response/ble/get_bleConfig_response.json`
  - Status: Missing in Command & Response Schema

