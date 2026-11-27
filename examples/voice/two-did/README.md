# Two-DID SIP routing and radio interoperability lab

These independent examples use fictional endpoints and extension numbers. The templates omit the transport, provider identification, registration, credentials, and RF connection settings. They illustrate boundaries for an isolated lab.

| Path | Example flow |
| --- | --- |
| U.S. inbound DID | SIP provider → Asterisk inbound context → 4101 Yealink → mailbox 4101 if unanswered |
| Canada inbound DID | SIP provider → Asterisk inbound context → parallel Linphone endpoints 4102 (MacBook Pro), 4103 (HP Windows 11), and 4104 (iPhone 14) → shared mailbox 4102 if unanswered |
| Internal calls | Registered endpoints dial 4101–4104 by number. Each has its own example mailbox. |
| Operator radio patch | An authorized operator selects a lab voice-to-radio or radio-to-voice patch separately. The conceptual path is authorized SIP endpoint ↔ Asterisk / ASL3 ↔ DVSwitch ↔ selected digital voice connector ↔ openSPOT4 Pro ↔ compatible radio. The reverse direction is tested independently. |
| Cellular PTT | iPhone 14 with RepeaterPhone → cellular data → an authorized ASL3/AllStarLink node selected from the global node directory. This path is separate from Linphone SIP calls and from using a phone hotspot as openSPOT internet access. |

The AnyTone DMR and Yaesu FT-70DR C4FM paths have separate test cases. The FT-70DR also supports analog FM. Treat the analog path as a separate approved RF interface test. The openSPOT4 Pro example here covers digital modes.

- [PJSIP endpoint and inbound context template](pjsip.conf.example)
- [DID, four-digit extension, and voicemail dialplan](extensions.conf.example)
- [Voicemail mailbox template](voicemail.conf.example)

The inbound context matches two explicit placeholder DIDs and reaches only the phone-ringing context. It has no route into the radio patch. The operator patch is a design and validation example, with no dialable cross-connect supplied.

## Validation matrix

| Test | Expected result |
| --- | --- |
| U.S. DID | Yealink rings. If unanswered, mailbox 4101 receives the message. |
| Canada DID | The three Linphone endpoints ring in parallel. If unanswered, shared mailbox 4102 receives the message. |
| Internal extension | Each four-digit number rings its assigned device. Verify two-way SIP audio and individual mailbox fallback. |
| Unknown DID and RF boundary | An unlisted number has no route. Neither known DID reaches an RF transmit path. |
| Operator patch | In the isolated lab, an operator deliberately enables the patch. Verify voice-to-radio and radio-to-voice independently, then clear the patch. |
| DMR and C4FM | Test AnyTone DMR and FT-70DR C4FM separately. Log the mode, selected connector, and audio in both directions. |
| Analog FM | Test on the separately approved analog RF interface. Record this result independently of the hotspot digital tests. |
| Cellular PTT | On cellular data, use RepeaterPhone to reach an authorized AllStarLink directory node. Record receive audio, PTT behavior, and disconnect. |

References: [Asterisk PJSIP routing](https://docs.asterisk.org/Configuration/Channel-Drivers/SIP/Configuring-res_pjsip/PJSIP-Configuration-Sections-and-Relationships/), [dialing PJSIP endpoints](https://docs.asterisk.org/Configuration/Channel-Drivers/SIP/Configuring-res_pjsip/Dialing-PJSIP-Channels/), [openSPOT4 cross modes](https://manuals.sharkrf.com/openspot4/en/cross-modes.html), and [RepeaterPhone](https://repeaterphone.com/).
