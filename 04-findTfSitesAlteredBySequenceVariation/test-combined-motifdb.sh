# Test for 04-combined-generateMotifDatabase-and-findTfSitesAlteredBySequenceVariation.py with motif DB generation
# This test uses example motif and sequence files from the 03-visualizeTfSitesOnSequences examples
# It verifies that the combined script works when optional motif generation parameters are provided

set -e

echo "Test: Motif DB generation + findTfSitesAlteredBySequenceVariation (PBX example)"

# Copy example files to current directory for test isolation
cp ../03-visualizeTfSitesOnSequences/example2/03-input_batch-pbx-pwms.txt test-motif-input.txt
cp ../03-visualizeTfSitesOnSequences/example2/03-input_zrs-enhancer.tsv test-dna-input.tsv

# Run the combined script with motif generation parameters
python 04-findTfSitesAlteredBySequenceVariation/04-combined-generateMotifDatabase-and-findTfSitesAlteredBySequenceVariation.py \
  --motif_input_file test-motif-input.txt \
  --motif_input_format pwm \
  -d test-dna-input.tsv \
  -n PBX \
  -s 0.8 \
  -e all \
  -R 200 \
  -S False \
  -z 320-490 \
  -O test-output

echo "Test completed. Output files:"
ls -lh test-output*

