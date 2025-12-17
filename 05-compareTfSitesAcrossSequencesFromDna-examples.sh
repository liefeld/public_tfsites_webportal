## testing: affinity data
echo "Example 1: Using Affinity Data"
python 05-compareTfSitesAcrossSequencesFromDna/05-compareTfSitesAcrossSequencesFromDna.py \
-e 05-compareTfSitesAcrossSequencesFromDna/example1/05-input_aligned-enhancers.tsv \
-g 05-compareTfSitesAcrossSequencesFromDna/example1/05-input_group-labels.tsv \
-a 05-compareTfSitesAcrossSequencesFromDna/example1/05-input_tf-affinity-info.tsv \
-f 05-compareTfSitesAcrossSequencesFromDna/example1/05-input_reference-file-list.tsv \
-b 0.1 \
-y both \
-n output \
-d 05-compareTfSitesAcrossSequencesFromDna/example1/05-outputs

## testing: pwm data
echo -e "\nExample 2: Using PWM Data"
python 05-compareTfSitesAcrossSequencesFromDna/05-compareTfSitesAcrossSequencesFromDna.py \
-e 05-compareTfSitesAcrossSequencesFromDna/example2/05-input_aligned-enhancers.tsv \
-g 05-compareTfSitesAcrossSequencesFromDna/example2/05-input_group-labels.tsv \
-p 05-compareTfSitesAcrossSequencesFromDna/example2/05-input_lhx2-pwm.txt \
-b 0.1 \
-s 0.8 \
-y both \
-n output \
-d 05-compareTfSitesAcrossSequencesFromDna/example2/05-outputs

# ## testing: lof hypothesis
# echo -e "\nExample 3: LOF hypothesis"
# python 05-compareTfSitesAcrossSequencesFromDna/05-compareTfSitesAcrossSequencesFromDna.py \
# -e 05-compareTfSitesAcrossSequencesFromDna/example3/05-input_aligned-enhancers.tsv \
# -g 05-compareTfSitesAcrossSequencesFromDna/example3/05-input_group-labels.tsv \
# -p 05-compareTfSitesAcrossSequencesFromDna/example3/05-input_lhx2-pwm.txt \
# -b 0.1 \
# -s 0.8 \
# -y lof \
# -n output \
# -d 05-compareTfSitesAcrossSequencesFromDna/example3/05-outputs

# ## testing: gof hypothesis
# echo -e "\nExample 4: GOF hypothesis"
# python 05-compareTfSitesAcrossSequencesFromDna/05-compareTfSitesAcrossSequencesFromDna.py \
# -e 05-compareTfSitesAcrossSequencesFromDna/example4/05-input_aligned-enhancers.tsv \
# -g 05-compareTfSitesAcrossSequencesFromDna/example4/05-input_group-labels.tsv \
# -p 05-compareTfSitesAcrossSequencesFromDna/example4/05-input_lhx2-pwm.txt \
# -b 0.1 \
# -s 0.8 \
# -y gof \
# -n output \
# -d 05-compareTfSitesAcrossSequencesFromDna/example4/05-outputs

# ## testing: signal to noise affinity data
# echo -e "\nExample 5: Signal-to-noise Affinity Data"
# python 05-compareTfSitesAcrossSequencesFromDna/05-compareTfSitesAcrossSequencesFromDna.py \
# -e 05-compareTfSitesAcrossSequencesFromDna/example5/05-input_aligned-enhancers.tsv \
# -g 05-compareTfSitesAcrossSequencesFromDna/example5/05-input_group-labels.tsv \
# -a 05-compareTfSitesAcrossSequencesFromDna/example5/05-input_tf-affinity-info.tsv \
# -f 05-compareTfSitesAcrossSequencesFromDna/example5/05-input_reference-file-list.tsv \
# -b 0.1 \
# -y both \
# -n output \
# -d 05-compareTfSitesAcrossSequencesFromDna/example5/05-outputs