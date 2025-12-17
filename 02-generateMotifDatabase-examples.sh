## testing: multiple PFMs input, no filtering
echo "Example 1: All JASPAR Vertebrate PFMs, no filtering"
python 02-generateMotifDatabase/02-generateMotifDatabase.py \
-i 02-generateMotifDatabase/example1/02-input_JASPAR2024-CORE-vertebrates-redundant-pfms-jaspar.txt \
-f pfm \
-p FALSE \
-b 0.25,0.25,0.25,0.25 \
-o 02-generateMotifDatabase/example1/02-output_all_jaspar_vertebrate_pfms.txt \

## testing: multiple keywords filtering
echo -e "\nExample 2: Multiple keywords (ETS family)"
python 02-generateMotifDatabase/02-generateMotifDatabase.py \
-i 02-generateMotifDatabase/example2/02-input_JASPAR2024-CORE-vertebrates-redundant-pfms-jaspar.txt \
-f pfm \
-k 02-generateMotifDatabase/example2/02-input_keywords-list=ETS,ETV,GABP,FLI,SPI.tsv \
-p FALSE \
-b 0.25,0.25,0.25,0.25 \
-o 02-generateMotifDatabase/example2/02-output_filtered-keywords=ETS,ETV,GABP,FLI,SPI \

# ## testing: single PFM input and output
# echo -e "\nExample 3: Single PFM input & output (LHX2)"
# python 02-generateMotifDatabase/02-generateMotifDatabase.py \
# -i 02-generateMotifDatabase/example3/02-input_lhx2_MA0700.1.jaspar \
# -f pfm \
# -p FALSE \
# -b 0.25,0.25,0.25,0.25 \
# -o 02-generateMotifDatabase/example3/02-output_lhx2-pwm.txt \

# ## testing: pwm input
# echo -e "\nExample 4: PWM input"
# python 02-generateMotifDatabase/02-generateMotifDatabase.py \
# -i 02-generateMotifDatabase/example4/02-input_pwms-filtered-keywords=ETS,ETV,GABP,FLI,SPI.txt \
# -f pwm \
# -k 02-generateMotifDatabase/example4/02-input_keywords-list=ETS.tsv \
# -p FALSE \
# -b 0.25,0.25,0.25,0.25 \
# -o 02-generateMotifDatabase/example4/02-output_ets-pwm.txt \

# ## testing: matrix id as keyword
# echo -e "\nExample 5: Matrix ID as keyword"
# python 02-generateMotifDatabase/02-generateMotifDatabase.py \
# -i 02-generateMotifDatabase/example5/02-input_pwms-filtered-keywords=ETS,ETV,GABP,FLI,SPI.txt \
# -f pwm \
# -k 02-generateMotifDatabase/example5/02-input_keywords-list=MA0098-4.tsv \
# -p FALSE \
# -b 0.25,0.25,0.25,0.25 \
# -o 02-generateMotifDatabase/example5/02-output_MA0098-4-ets1-pwm.txt \

# ## testing: with pseudocounts
# echo -e "\nExample 6: With pseudocounts"
# python 02-generateMotifDatabase/02-generateMotifDatabase.py \
# -i 02-generateMotifDatabase/example6/02-input_lhx2_MA0700.1.jaspar \
# -f pfm \
# -p TRUE \
# -b 0.25,0.25,0.25,0.25 \
# -o 02-generateMotifDatabase/example6/02-output_lhx2-with-pseudocounts-pwm.txt \

# ## testing: with custom background freq
# echo -e "\nExample 7: With custom background freq"
# python 02-generateMotifDatabase/02-generateMotifDatabase.py \
# -i 02-generateMotifDatabase/example7/02-input_lhx2_MA0700.1.jaspar \
# -f pfm \
# -p FALSE \
# -b 0.2,0.4,0.4,0.2 \
# -o 02-generateMotifDatabase/example7/02-output_lhx2-with-custom-backfreq-pwm.txt \

# ## testing: with hocomoco ets pwm
# echo -e "\nExample 8: Filter multiple HOCOMOCO ETS PWMs"
# python 02-generateMotifDatabase/02-generateMotifDatabase.py \
# -i 02-generateMotifDatabase/example8/ETS1-and-2-hocomoco.pwm \
# -f pwm \
# -p FALSE \
# -b 0.25,0.25,0.25,0.25 \
# -o 02-generateMotifDatabase/example8/02-output_hocomoco-ets-pwm.txt \

# ## testing: with uniprobe ets pwm
# echo -e "\nExample 9: With a single Uniprobe HOXA13 PWM"
# python 02-generateMotifDatabase/02-generateMotifDatabase.py \
# -i 02-generateMotifDatabase/example9/Hoxa13_3126.1_pwm.txt \
# -f pwm \
# -p FALSE \
# -b 0.25,0.25,0.25,0.25 \
# -o 02-generateMotifDatabase/example9/02-output_uniprobe-hoxa13-pwm.txt \