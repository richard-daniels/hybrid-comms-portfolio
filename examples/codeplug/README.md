# Radio codeplug planning worksheets

| Radio | Worksheet | What to review |
| --- | --- | --- |
| AnyTone 878 family | [DMR channel planning CSV](anytone-878-dmr-worksheet.csv) | Channel mode, color code, time slot, contact alias, RX group, and zone membership. |
| Yaesu FT-70DR | [Analog FM and digital C4FM planning CSV](yaesu-ft70dr-worksheet.csv) | Memory label, selected mode, frequency fields, and any required repeater shift or tone. |

The CSVs are for planning and documentation. They are not CPS or ADMS import files. Frequencies, channel access settings, and operational identifiers are blank. AnyTone documents the **AT-D878UVII Plus**. The requested **AT-D878UVIII** suffix was not verified in the manufacturer catalog, so the AnyTone worksheet is model-neutral within the 878 family. Use the radio label and matching software when preparing a device-specific file. [AnyTone product page](https://www.anytone.net/pro_info102.html) · [Yaesu FT-70DR resources](https://www.yaesu.com/product-detail.aspx?CatName=VHF%2FUHF%2FHandhelds&Model=FT-70DR)

## openSPOT interoperability check

Use an isolated, approved lab setup. Verify the radio and hotspot are using the intended mode. Confirm receive audio in each direction using an authorized test source, record which device and mode were exercised, and capture a simple pass or fail result. Test the DMR and C4FM paths separately so a successful result in one mode does not mask a failure in the other.
