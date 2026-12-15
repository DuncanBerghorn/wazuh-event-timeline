# Windows alerts in Wazuh · 560 milliseconds apart

I traced a process launch and a failed sign-in from my Windows Server lab to two Wazuh alerts. The timestamps were close enough to investigate together. To decide whether the events were related, I’d need the account, source and logon type.

| Recorded time in UTC | Windows event | Wazuh rule | Elapsed |
| --- | --- | --- | --- |
| 17:10:49.021 | Sysmon 1 · Process creation | 110100 | 0 ms |
| 17:10:49.581 | Security 4625 · Failed logon | 60122 | 560 ms |

![Illustration of the two lab records, transcribed from saved alerts](events.png)

## Reproduce the interval

Run from the repository root with Python 3.10 or newer. The script reads [two sanitized rows](alerts.csv) locally and uses the standard library.

```sh
python3 timeline.py
python3 -m unittest -v
```

[The parser](timeline.py) validates millisecond precision, sorts the rows and subtracts the earliest timestamp. [The tests](test_timeline.py) cover reversed input, crossing a minute boundary, invalid timestamps and an empty file.

**Scope.** All rows must come from one UTC day. A time without a date is ambiguous across midnight. These records show the interval between alerts. Measuring collection delay would also require the original event times and synchronized clocks.

## What I verified in the lab

In VMware I verified three enabled practice accounts, checked the analyst account’s group membership and confirmed DNS service discovery. I checked the logging policy and Wazuh agent status, then verified that the expected events actually appeared. I left account and machine identifiers out of the public data.

[Source records and arithmetic](verification.md) · [Wazuh case study](https://duncan.coastalritechhelp.com/#wazuh-monitoring) · [Active Directory lab](https://duncan.coastalritechhelp.com/#ad-lab)
