# Windows event timeline in Wazuh

Windows · Wazuh · [Portfolio](https://duncan.coastalritechhelp.com/#wazuh-monitoring) · [Duncan Berghorn](https://www.linkedin.com/in/duncanberghorn/)

I wanted to follow a process launch and a failed sign-in from Windows Server to the alerts they triggered in Wazuh.

## Setup

In a VMware lab, I collected Sysmon and Windows Security events through the Wazuh agent and compared the source event IDs with the matching rules.

## Active Directory checks in the same lab

In my Windows Server practice domain, I verified three enabled accounts and checked the analyst account’s group membership. I also checked the following items in the saved lab reports.

| Check | Observed result | What it tells me |
| --- | --- | --- |
| DNS | Domain and directory service records resolved | The lab could locate the directory service. |
| Group Policy | Logging policy enabled | I still needed to check whether events were collected. |
| Wazuh | Agent active | I could move on to matching the actual records. |

These are results from my own lab. I’ve left out account names and machine identifiers.

## What I checked

At 17:10:49.021 UTC, Sysmon event 1 matched rule 110100. At 17:10:49.581 UTC, Security event 4625 matched rule 60122.

![Two saved Wazuh alert records in UTC](events.png)

## What I learned

The timestamps alone could not establish a connection between the two events. For a failed sign-in, I would also check the account, source and logon type.

This was a learning lab with AI assistance during setup and testing. The results describe my own lab. Device and account details have been omitted where appropriate.

## Reproduce the 560 ms gap

This AI-assisted Python demo reads a sanitized transcription of the two lab alerts. The illustration above shows the same records. Run it offline with Python 3.10 or later.

```sh
python3 timeline.py
python3 -m unittest -v
```

The script sorts alerts from one UTC day and reports elapsed time from the first record. The sample yields +0 ms for Sysmon and +560 ms for Security. It cannot measure how long either alert took to reach Wazuh.

[Review the checks](verification.md)
