echo "Example 1: GATA PBM Primary TF + All Posterior Limb TF PWMs"
python 07-perturbTfSiteWithoutSideEffects/07-perturbTfSiteWithoutSideEffects.py \
-s AAAGATAACGGCATGCTAGATTA \
-n GATA \
-a 07-perturbTfSiteWithoutSideEffects/example1/Gata6_signal-to-noise-affinity-data.tsv \
-c NNGATANN \
-e del \
-P 07-perturbTfSiteWithoutSideEffects/example1/subset-PWMs-E9.5-Forelimb-Jaspar-Posterior.txt \
-M 0.8 \
-B 0.1 \
-d 07-perturbTfSiteWithoutSideEffects/example1/outputs

# echo "Example 2: GATA PBM Primary TF + All PBMs"
# python 07-perturbTfSiteWithoutSideEffects/07-perturbTfSiteWithoutSideEffects.py \
# -s AAAGATAACGGCATGCTAGATTA \
# -n GATA \
# -a 07-perturbTfSiteWithoutSideEffects/example2/Gata6_signal-to-noise-affinity-data.tsv \
# -c NNGATANN \
# -e del \
# -A 07-perturbTfSiteWithoutSideEffects/example2/all-pbm-affinity-information.tsv \
# -F 07-perturbTfSiteWithoutSideEffects/example2/all-pbm-reference-file-list.tsv \
# -B 0.1 \
# -d 07-perturbTfSiteWithoutSideEffects/example2/outputs

# # added extra nucleotide to beginning of input seq bc this pwm is longer before the GATA core
# echo "Example 3: GATA PWM Primary TF + All Posterior Limb TF PWMs"
# python 07-perturbTfSiteWithoutSideEffects/07-perturbTfSiteWithoutSideEffects.py \
# -s AAAAGATAACGGCATGCTAGATTA \
# -n GATA \
# -p 07-perturbTfSiteWithoutSideEffects/example3/GATA6-MA1104.1-pwm.txt \
# -m 0.8 \
# -e del \
# -P 07-perturbTfSiteWithoutSideEffects/example3/subset-PWMs-E9.5-Forelimb-Jaspar-Posterior.txt \
# -M 0.8 \
# -B 0.1 \
# -d 07-perturbTfSiteWithoutSideEffects/example3/outputs