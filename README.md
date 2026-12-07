# printer-toner-cartridge-compatibility-checker

Check installed toner cartridges against a compatibility list from two CSVs: COMPATIBLE, INCOMPATIBLE, or UNKNOWN CARTRIDGE when the cartridge is not in the list.

Sample input is included (sample-printers.csv, sample-cartridges.csv).

## How to run

```sh
python3 main.py sample-printers.csv sample-cartridges.csv
```

## Example output

```
Cartridge compatibility check: 6 printers, 4 cartridges listed
PRN-03 (Brother HL-L2350DW) TN-760: INCOMPATIBLE - TN-760 does not list Brother HL-L2350DW as compatible
PRN-06 (Canon imageCLASS MF445dw) CF258A: INCOMPATIBLE - CF258A does not list Canon imageCLASS MF445dw as compatible
PRN-05 (HP LaserJet Pro M404n) XX-9999: UNKNOWN CARTRIDGE - cartridge XX-9999 is not in the compatibility list
PRN-01 (HP LaserJet Pro M404n) CF258A: COMPATIBLE - CF258A (Standard yield) fits HP LaserJet Pro M404n
PRN-02 (HP LaserJet Pro M404dn) CF258X: COMPATIBLE - CF258X (High yield) fits HP LaserJet Pro M404dn
PRN-04 (Brother HL-L2370DW) TN-730: COMPATIBLE - TN-730 (Standard yield) fits Brother HL-L2370DW
2 incompatible, 1 unknown cartridge(s), 3 compatible.
```

Standard library only. Run the tests with `python3 -m unittest discover`.
