# Windows event timeline in Wazuh — verification

| UTC | Windows source | Event | Rule |
|---|---|---|---|
| 17:10:49.021 | Sysmon/Operational | 1 | 110100 |
| 17:10:49.581 | Security | 4625 | 60122 |

581 − 21 = 560 milliseconds. These are recorded alert timestamps. This interval does not measure forwarding delay. The illustration reproduces the saved records, not a dashboard capture.
