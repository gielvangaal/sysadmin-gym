# Progress

## Purpose

Track personal RHCSA knowledge and recall from guided drills and practical exercises. This file complements, but does not replace, the automatic local training history in `progress/events.jsonl`.

## Knowledge assessment

Last updated: 2026-12-06

| Topic | Status | Evidence / attention point | Next review |
| --- | --- | --- | --- |
| IPv6 address classification | Needs repetition | Initially forgot global-unicast classification; subsequently answered all five address categories correctly in a guided drill. | Classify unfamiliar addresses without a reference table. |
| IPv4 static routes | Developing | Corrected the distinction between destination and next hop; default gateway must remain empty for a connection without a default route. | Configure and verify a static route independently. |
| Persistent kernel arguments | Developing | Successfully used `grubby --args=audit=1 --update-kernel=ALL`; verified both boot entries. Post-reboot verification not observed. | Recall command independently and verify `/proc/cmdline`. |
| NetworkManager DNS | Developing | Previously practiced persistent DNS servers and search domains; profile settings verified. | Repeat independently and distinguish profile from active resolver settings. |

## Assessment rules

- **Not assessed:** no reliable evidence yet.
- **Needs repetition:** recall is inconsistent or assistance is required.
- **Developing:** demonstrated with guidance or limited independent evidence.
- **Independent:** completed correctly without assistance.
- **Retained:** demonstrated independently on multiple separate days.

Assess topics individually. Record observed evidence, not assumed mastery. Correct answers immediately after explanation do not establish long-term retention. Revisit weak topics in later sessions, one question at a time.

## Session log

### 2026-12-06

- IPv6 classification: 5/5 after refresher (unique-local, multicast, link-local, global-unicast, loopback).
- Static routing: reviewed next hop versus destination and default route.
- Kernel arguments: persistent configuration verified for normal and rescue boot entries; running kernel after reboot not yet confirmed.

## Practical training

Automatic pass/fail history remains local in `progress/events.jsonl`. Do not duplicate every machine-generated result here; record meaningful milestones or recurring knowledge gaps when supported by evidence.
