echo -e "\nExample 8: Combined script - Generate motif database and visualize TF sites"
python 03-visualizeTfSitesOnSequences/03-combined-generateMotifDatabase-and-visualizeTfSitesOnSequences.py \
--motif_input_file 03-visualizeTfSitesOnSequences/example8/02-input_JASPAR2024-CORE-vertebrates-redundant-pfms-jaspar.txt \
--motif_input_format pfm \
--motif_output_name generated_motif_database.txt \
-d 03-visualizeTfSitesOnSequences/example8/03-input_zrs-enhancer.tsv \
-m 0.7 \
-c grey \
-s False \
-r 200 \
-z 320-490 \
-o 03-output
