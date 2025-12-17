## ets without header
echo "Example 1: ETS1 without header"
python 01-normalizeTfDnaAffinityData/01-normalizeTfDnaAffinityData.py \
-r 01-normalizeTfDnaAffinityData/example1/01-input_ets-raw-pbm-data.txt \
-d 1 \
-a 4 \
-p FALSE \
-b NNGGAWNN \
-R 200 \
-S FALSE \
-o 01-normalizeTfDnaAffinityData/example1/01-output \

## gata with header
echo -e  "\nExample 2: GATA4 with header"
python 01-normalizeTfDnaAffinityData/01-normalizeTfDnaAffinityData.py \
-r 01-normalizeTfDnaAffinityData/example2/01-input_gata4-raw-pbm-data.txt \
-d 1 \
-a 4 \
-p TRUE \
-b NNGATANN \
-R 200 \
-S FALSE \
-o 01-normalizeTfDnaAffinityData/example2/01-output \