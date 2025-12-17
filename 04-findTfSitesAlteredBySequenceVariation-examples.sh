# testing: aff data, no zoom
echo "Example 1: Using affinity data, custom aff opt/red thresholds"
python 04-findTfSitesAlteredBySequenceVariation/04-findTfSitesAlteredBySequenceVariation.py \
-d 04-findTfSitesAlteredBySequenceVariation/example1/04-input_zrs-enhancer.tsv \
-n ETS \
-D NNGGAWNN \
-r 04-findTfSitesAlteredBySequenceVariation/example1/04-input_ets1-pbm.tsv \
-e all \
-o 1.5 \
-b 0.9 \
-R 200 \
-S False \
-O 04-findTfSitesAlteredBySequenceVariation/example1/04-output

## testing: pwm data, with zoom
echo -e "\nExample 2: Using PWM data, with zoom"
python 04-findTfSitesAlteredBySequenceVariation/04-findTfSitesAlteredBySequenceVariation.py \
-d 04-findTfSitesAlteredBySequenceVariation/example2/04-input_zrs-enhancer.tsv \
-n PBX \
-p 04-findTfSitesAlteredBySequenceVariation/example2/04-input_pbx2-pwm.txt  \
-s 0.8 \
-e all \
-R 200 \
-S False \
-z 320-490 \
-O 04-findTfSitesAlteredBySequenceVariation/example2/04-output

# ## testing: one snv effect
# echo -e "\nExample 3: One SNV effect"
# python 04-findTfSitesAlteredBySequenceVariation/04-findTfSitesAlteredBySequenceVariation.py \
# -d 04-findTfSitesAlteredBySequenceVariation/example3/04-input_zrs-enhancer.tsv \
# -n ETS \
# -D NNGGAWNN \
# -r 04-findTfSitesAlteredBySequenceVariation/example3/04-input_ets1-pbm.tsv \
# -e dec \
# -R 200 \
# -S False \
# -O 04-findTfSitesAlteredBySequenceVariation/example3/04-output

# ## testing: multiple snv effects
# echo -e "\nExample 4: Multiple SNV effects"
# python 04-findTfSitesAlteredBySequenceVariation/04-findTfSitesAlteredBySequenceVariation.py \
# -d 04-findTfSitesAlteredBySequenceVariation/example4/04-input_zrs-enhancer.tsv \
# -n ETS \
# -D NNGGAWNN \
# -r 04-findTfSitesAlteredBySequenceVariation/example4/04-input_ets1-pbm.tsv \
# -e inc,denovo \
# -R 200 \
# -S False \
# -O 04-findTfSitesAlteredBySequenceVariation/example4/04-output

# ## testing: output svg format
# echo -e "\nExample 5: Output in svg format"
# python 04-findTfSitesAlteredBySequenceVariation/04-findTfSitesAlteredBySequenceVariation.py \
# -d 04-findTfSitesAlteredBySequenceVariation/example5/04-input_zrs-enhancer.tsv \
# -n ETS \
# -D NNGGAWNN \
# -r 04-findTfSitesAlteredBySequenceVariation/example5/04-input_ets1-pbm.tsv \
# -e inc,denovo \
# -R 200 \
# -S True \
# -O 04-findTfSitesAlteredBySequenceVariation/example5/04-output

# ## testing: multiple sequences input
# echo -e "\nExample 6: Multiple sequences input"
# python 04-findTfSitesAlteredBySequenceVariation/04-findTfSitesAlteredBySequenceVariation.py \
# -d 04-findTfSitesAlteredBySequenceVariation/example6/04-input_zrs-portions.tsv \
# -n ETS \
# -D NNGGAWNN \
# -r 04-findTfSitesAlteredBySequenceVariation/example6/04-input_ets1-pbm.tsv \
# -e inc,denovo \
# -R 200 \
# -S False \
# -O 04-findTfSitesAlteredBySequenceVariation/example6/04-output

# ## testing: signal to noise affinity data
# echo "Example 7: Signal-to-noise affinity data"
# python 04-findTfSitesAlteredBySequenceVariation/04-findTfSitesAlteredBySequenceVariation.py \
# -d 04-findTfSitesAlteredBySequenceVariation/example7/04-input_zrs-enhancer.tsv \
# -n ETS \
# -D NNGGAWNN \
# -r 04-findTfSitesAlteredBySequenceVariation/example7/03-Ets1_signal-to-noise-affinity-data.tsv \
# -e all \
# -o 1.5 \
# -b 0.9 \
# -R 200 \
# -S False \
# -z 320-490 \
# -O 04-findTfSitesAlteredBySequenceVariation/example7/04-output