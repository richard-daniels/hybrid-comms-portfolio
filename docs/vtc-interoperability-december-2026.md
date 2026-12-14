# Distributed SIP Conferencing & External VTC — December 2026

An independent FreeSWITCH/FSPBX multimedia testbed provides SIP audio/video conferences, native softphone interoperability, and a controlled external SIP VTC test route. During December sustainment, conference call routing was restored using PBX-managed conference dialplans, explicit SIP call answer, and DTMF PIN prompts; operator tests in Zoiper and Linphone passed.

## Three public SIP test destinations reviewed

| External test endpoint | Observed test result | Qualification |
| --- | --- | --- |
| **Pexip** — `test@pexip.me` | **PASS** in the controlled lab test | H.264 and media RTP negotiated using the controlled external test path. Availability depends on the external provider. |
| **TrueConf** — `echotest@trueconf.com` | **NO_ANSWER** | DNS resolution worked, but the SIP call did not answer; reliability not established. |
| **Cisco TAC loopback** — `loopback@rtp.ciscotac.net` | **NO_ANSWER** | SIP discovery worked, but the call did not answer; reliability not established. |

The three addresses are **test candidates, not three validated reliable services**. Do not claim that third-party availability is guaranteed or that a successful call in December establishes current availability.

## Engineering controls and lessons

- Manage conference PINs once through the PBX conference application, which generates the call-routing XML. Do not duplicate credentials in manual dialplan records.
- Answer the SIP call before playback of a PIN prompt so compatible desktop clients expose their in-call DTMF controls.
- Disable overlapping manually created dialplan entries and validate calls before cleanup.
- Preserve separation between authorized private SIP service routes and amateur radio / public telephone access.
- Deferred verification still includes recovery drills, broader endpoint regression, and comprehensive listener/firewall exposure checks.

This public summary omits private overlay addresses, database backups, live configuration dumps, and credentials. The results are operator-reported lab observations, not independent certification or third-party endorsements.
