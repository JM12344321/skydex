#!/bin/bash
# 47 Gaia DR4 spectra, Gaia's pairs of speeds, the long sky orbit (ESA), the entry's list of visits, dwarf table of Pecaut & Mamajek
I=6454667205379624704; mkdir -p entry d/sp
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/hd-197906-inner-pair/epochs.csv -o entry/epochs.csv
g(){ curl -sG -m 110 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PARAMETERS_RVS_DOUBLE d/dbl.csv; g EPOCH_SPECTRUM_RVS d/sp.zip; python3 -m zipfile -e d/sp.zip d/sp
python3 tap.py d/nss.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=$I"   # the long orbit; its values are typed into sep.py
curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o d/eem.txt
