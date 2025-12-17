## testing: both aff and pwm data
echo "Example 1: Using both Affinity and PWM Data"
python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
-d 03-visualizeTfSitesOnSequences/example1/03-input_zrs-enhancer.tsv \
-t 03-visualizeTfSitesOnSequences/example1/03-input_tf-information.tsv \
-R 03-visualizeTfSitesOnSequences/example1/03-input_reference-file-list.tsv \
-p 03-visualizeTfSitesOnSequences/example1/03-input_batch-pbx-pwms.txt \
-m 0.8 \
-c grey \
-s False \
-r 200 \
-z 320-490 \
-o 03-visualizeTfSitesOnSequences/example1/03-output

## testing: only pwm data and diff pwm threshold
echo -e "\nExample 2: Using only PWM Data"
python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
-d 03-visualizeTfSitesOnSequences/example2/03-input_zrs-enhancer.tsv \
-p 03-visualizeTfSitesOnSequences/example2/03-input_batch-pbx-pwms.txt \
-m 0.7 \
-c grey \
-s False \
-r 200 \
-z 320-490 \
-o 03-visualizeTfSitesOnSequences/example2/03-output

# ## testing: only affinity data
# echo -e "\nExample 3: Using only Affinity Data"
# python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
# -d 03-visualizeTfSitesOnSequences/example3/03-input_zrs-enhancer.tsv \
# -t 03-visualizeTfSitesOnSequences/example3/03-input_tf-information.tsv \
# -R 03-visualizeTfSitesOnSequences/example3/03-input_reference-file-list.tsv \
# -s False \
# -r 200 \
# -z 320-490 \
# -o 03-visualizeTfSitesOnSequences/example3/03-output

# ## testing: no zoom
# echo -e "\nExample 4: No zoom"
# python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
# -d 03-visualizeTfSitesOnSequences/example4/03-input_zrs-enhancer.tsv \
# -p 03-visualizeTfSitesOnSequences/example4/03-input_batch-pbx-pwms.txt \
# -m 0.8 \
# -c grey \
# -s False \
# -r 200 \
# -o 03-visualizeTfSitesOnSequences/example4/03-output

# ## testing: svg format
# echo -e "\nExample 5: Output in svg format"
# python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
# -d 03-visualizeTfSitesOnSequences/example5/03-input_zrs-enhancer.tsv \
# -p 03-visualizeTfSitesOnSequences/example5/03-input_batch-pbx-pwms.txt \
# -m 0.8 \
# -c grey \
# -s True \
# -r 200 \
# -o 03-visualizeTfSitesOnSequences/example5/03-output

# ## testing: multiple sequences input
# echo -e "\nExample 6: Multiple sequences input"
# python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
# -d 03-visualizeTfSitesOnSequences/example6/03-input_zrs-portions.tsv \
# -p 03-visualizeTfSitesOnSequences/example6/03-input_batch-pbx-pwms.txt \
# -m 0.8 \
# -c grey \
# -s False \
# -r 200 \
# -o 03-visualizeTfSitesOnSequences/example6/03-output

# ## testing: signal to noise affinity data
# echo -e "\nExample 7: Signal-to-noise affinity data"
# python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
# -d 03-visualizeTfSitesOnSequences/example7/03-input_zrs-enhancer.tsv \
# -t 03-visualizeTfSitesOnSequences/example7/03-input_tf-information.tsv \
# -R 03-visualizeTfSitesOnSequences/example7/03-input_reference-file-list.tsv \
# -p 03-visualizeTfSitesOnSequences/example7/03-input_batch-pbx-pwms.txt \
# -m 0.8 \
# -c grey \
# -s False \
# -r 200 \
# -z 320-490 \
# -o 03-visualizeTfSitesOnSequences/example7/03-output

# ## testing: combined script with motif database generation
# echo -e "\nExample 8: Combined script - Generate motif database and visualize TF sites"
# python 03-visualizeTfSitesOnSequences/03-combined-generateMotifDatabase-and-visualizeTfSitesOnSequences.py \
# --motif_input_file 03-visualizeTfSitesOnSequences/example8/02-input_JASPAR2024-CORE-vertebrates-redundant-pfms-jaspar.txt \
# --motif_input_format pfm \
# --motif_output_name generated_motif_database.txt \
# -d 03-visualizeTfSitesOnSequences/example8/03-input_zrs-enhancer.tsv \
# -m 0.7 \
# -c grey \
# -s False \
# -r 200 \
# -z 320-490 \
# -o 03-output



# ## testing: tutorial
# echo -e "\ntutorial example"
# python 03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py \
# -d 03-visualizeTfSitesOnSequences/tutorial-example/01-input_zrs-enhancer.tsv \
# -t 03-visualizeTfSitesOnSequences/tutorial-example/02-input_tf-info-ets1-hoxa13-lhx2-hand2.tsv \
# -R 03-visualizeTfSitesOnSequences/tutorial-example/08-input_reference-file-list.tsv \
# -p 03-visualizeTfSitesOnSequences/tutorial-example/07-input_pbx-pfm-MA1113.3.txt \
# -m 0.7 \
# -c grey \
# -s False \
# -r 200 \
# -o 03-visualizeTfSitesOnSequences/tutorial-example/03-output
