#!/bin/bash

# Simple validation script to check if all examples have required input files
echo "Validating 03-visualizeTfSitesOnSequences examples..."

cd /Users/liefeld/GenePattern/gp_dev/modules/tfsites.common_docker/tfsites-webportal

# Check if required scripts exist
echo "Checking scripts..."
if [ -f "03-visualizeTfSitesOnSequences/03-visualizeTfSitesOnSequences.py" ]; then
    echo "✓ Original script exists"
else
    echo "✗ Original script missing"
fi

if [ -f "03-visualizeTfSitesOnSequences/03-combined-generateMotifDatabase-and-visualizeTfSitesOnSequences.py" ]; then
    echo "✓ Combined script exists"
else
    echo "✗ Combined script missing"
fi

# Check example directories and key input files
for i in {1..8}; do
    echo "Checking example$i..."
    if [ -d "03-visualizeTfSitesOnSequences/example$i" ]; then
        echo "  ✓ Directory exists"
        
        # Check for DNA sequences file (required for all examples)
        if ls 03-visualizeTfSitesOnSequences/example$i/*zrs*.tsv 1> /dev/null 2>&1; then
            echo "  ✓ DNA sequences file found"
        else
            echo "  ✗ DNA sequences file missing"
        fi
        
        # Special check for example 8 (combined script)
        if [ $i -eq 8 ]; then
            if [ -f "03-visualizeTfSitesOnSequences/example8/02-input_JASPAR2024-CORE-vertebrates-redundant-pfms-jaspar.txt" ]; then
                echo "  ✓ JASPAR motif database file found"
            else
                echo "  ✗ JASPAR motif database file missing"
            fi
        fi
    else
        echo "  ✗ Directory missing"
    fi
done

echo "Validation complete!"
