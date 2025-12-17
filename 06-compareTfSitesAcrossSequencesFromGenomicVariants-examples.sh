## ETS example with affinity data
echo "Example 1: Using Affinity Data"
python 06-compareTfSitesAcrossSequencesFromGenomicVariants/06-compareTfSitesAcrossSequencesFromGenomicVariants.py \
-g 06-compareTfSitesAcrossSequencesFromGenomicVariants/example1/06-input_hg19_chr2seq.pkl \
-v 06-compareTfSitesAcrossSequencesFromGenomicVariants/example1/06-input_law2025_cancer_variants.tsv \
-t 1 \
-w 8 \
-a 06-compareTfSitesAcrossSequencesFromGenomicVariants/example1/06-input_tf-affinity-info.tsv \
-f 06-compareTfSitesAcrossSequencesFromGenomicVariants/example1/06-input_reference-file-list.tsv \
-m 0.1 \
-d 06-compareTfSitesAcrossSequencesFromGenomicVariants/example1/06-outputs/

# ## ETS family TFs example with pwm data
# echo -e "\nExample 2: Using PWM Data"
# python 06-compareTfSitesAcrossSequencesFromGenomicVariants/06-compareTfSitesAcrossSequencesFromGenomicVariants.py \
# -g 06-compareTfSitesAcrossSequencesFromGenomicVariants/example2/06-input_hg19_chr2seq.pkl \
# -v 06-compareTfSitesAcrossSequencesFromGenomicVariants/example2/06-input_law2025_cancer_variants.tsv \
# -t 1 \
# -w 8 \
# -p 06-compareTfSitesAcrossSequencesFromGenomicVariants/example2/06-input_pwms-keywords-ETS-ETV-GABP-FLI-SPI.txt \
# -m 0.1 \
# -s 0.8 \
# -d 06-compareTfSitesAcrossSequencesFromGenomicVariants/example2/06-outputs/

# ## ETS family TFs example with pwm data
# echo -e "\nExample 3: Polydactyly SNVs Example"
# python 06-compareTfSitesAcrossSequencesFromGenomicVariants/06-compareTfSitesAcrossSequencesFromGenomicVariants.py \
# -g 06-compareTfSitesAcrossSequencesFromGenomicVariants/example3/hg38.fa.chr2seq.pydict.pickle \
# -v 06-compareTfSitesAcrossSequencesFromGenomicVariants/example3/Polydactyly_SNVs.tsv \
# -t 1 \
# -w 8 \
# -p 06-compareTfSitesAcrossSequencesFromGenomicVariants/example3/E9.5-Forelimb-Alx4-Jaspar-6-20.txt \
# -m 0.1 \
# -s 0.85 \
# -d 06-compareTfSitesAcrossSequencesFromGenomicVariants/example3/06-outputs/


# ## myc
# echo -e "\nExample: myc"
# python 06-compareTfSitesAcrossSequencesFromGenomicVariants/06-compareTfSitesAcrossSequencesFromGenomicVariants.py \
# -g saturated-mutagenesis/06-input_hg19_chr2seq.pkl \
# -v saturated-mutagenesis/MYCrs6983267-top-ten-gof-variants-hg19.tsv \
# -t 1 \
# -w 8 \
# -p 02-generateMotifDatabase/example1/02-input_JASPAR2024-CORE-vertebrates-redundant-pfms-jaspar.txt \
# -m 0.1 \
# -s 0.85 \
# -d saturated-mutagenesis/outputs

# ## bcl11a
# echo -e "\nExample: bcl11a"
# python 06-compareTfSitesAcrossSequencesFromGenomicVariants/06-compareTfSitesAcrossSequencesFromGenomicVariants.py \
# -g saturated-mutagenesis/06-input_hg19_chr2seq.pkl \
# -v saturated-mutagenesis/bcl11a-top-ten-gof-variants-hg19.tsv \
# -t 1 \
# -w 8 \
# -p 02-generateMotifDatabase/example1/02-input_JASPAR2024-CORE-vertebrates-redundant-pfms-jaspar.txt \
# -m 0.1 \
# -s 0.85 \
# -d saturated-mutagenesis/bcl11a-outputs