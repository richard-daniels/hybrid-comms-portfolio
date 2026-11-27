# Voice and radio integration examples

These excerpts use fictional labels and omit deployment-specific values. Review them side by side with the vendor documentation before adapting them to an isolated test system.

| File | What it demonstrates |
| --- | --- |
| [ASL3 rpt.conf excerpt](rpt.conf.example) | A node inherits a template and can override an accounting label. |
| [Asterisk PJSIP excerpt](pjsip.conf.example) | A fictional lab endpoint points to a dedicated dialplan context. |
| [Asterisk dialplan excerpt](extensions.conf.example) | A local echo extension helps check bidirectional SIP audio. |
| [DVSwitch Analog Bridge excerpt](Analog_Bridge.ini.example) | USRP audio and AMBE frames sit on different sides of the bridge. |

## Example signal path

SIP softphone → Asterisk test context → local echo test.

For bridge validation, check the two sides independently before joining them: ASL3 audio ↔ DVSwitch Analog Bridge ↔ digital voice path.

Start by confirming SIP audio in both directions. Then check bridge format, direction, and audio in each direction with an approved lab source. Record whether the issue is signaling, the audio path, or the bridge. No public node, trunk, radio transmit settings, or credentials are included.

References: [ASL3 configuration structure](https://allstarlink.github.io/config/config-structure/), [ASL3 template inheritance](https://allstarlink.github.io/adv-topics/conftmpl/), and [DVSwitch Analog Bridge configuration example](https://github.com/DVSwitch/Analog_Bridge/blob/bookworm/opt/Analog_Bridge/Analog_Bridge.ini). For repository structure, see the [DVSwitch filesystem mirror guide](https://github.com/DVSwitch/Analog_Bridge/blob/bookworm/DVSwitch%20Filesystem-Mirror.md).

[See the two-DID lab](two-did/) for desktop and mobile Linphone endpoints, Yealink, four-digit extensions, voicemail, and a separate operator patch test matrix.
