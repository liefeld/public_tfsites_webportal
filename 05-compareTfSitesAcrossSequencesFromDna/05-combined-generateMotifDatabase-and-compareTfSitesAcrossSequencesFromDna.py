#!/usr/bin/env python3

import sys, getopt
import os
import subprocess

helpMessage='''05-combined-generateMotifDatabase-and-compareTfSitesAcrossSequencesFromDna.py combines the functionality of 02-generateMotifDatabase and 05-compareTfSitesAcrossSequencesFromDna.

If motif database generation parameters are provided, it will first run 02-generateMotifDatabase.py and use its output as the pwm_input for 05-compareTfSitesAcrossSequencesFromDna.py.
If motif database generation parameters are not provided, it will run 05-compareTfSitesAcrossSequencesFromDna.py directly.

MOTIF DATABASE GENERATION PARAMETERS (optional - if any are provided, motif database generation will run):
  --motif_input_file                            File containing matrix data for motif database generation
  --motif_input_format                          Specify whether input file contains PFMs or PWMs
  --motif_filter_keywords                       File containing a list of keywords used to filter PFMs
  --motif_use_pseudocounts                      Whether to use pseudocounts (default: False)
  --motif_background_frequencies                Background frequency for each nucleotide (comma-separated string in order of ATGC)
  --motif_output_name                           Name of motif database output file (if not provided, temporary file will be used)

COMPARE TF SITES ACROSS SEQUENCES FROM DNA PARAMETERS (required for analysis):
  -e --enhancer_dna_alignment_table             DNA alignment table (required)
  -g --enhancer_functional_group_table          Functional group table (required)
  -a --tf_affinity_information                  TF affinity information
  -f --tf_affinity_files                        TF affinity files
  -p --pwm_input                                PWM input (will be overridden if motif generation runs)
  -b --minimum_binding_change                   Minimum binding change
  -s --minimum_pwm_score                        Minimum PWM score
  -y --hypothesis                               Hypothesis
  -n --output_name                              Output name
  -d --outdir                                   Output directory
  -h --help                                     Show this help message'''

def main(argv):
    # Motif database generation parameters (prefixed with motif_)
    motif_input_file = ''
    motif_input_format = ''
    motif_filter_keywords = ''
    motif_use_pseudocounts = ''
    motif_background_frequencies = ''
    motif_output_name = ''

    # Compare TF sites across sequences parameters
    enhancer_dna_alignment_table = ''
    enhancer_functional_group_table = ''
    tf_affinity_information = ''
    tf_affinity_files = ''
    pwm_input = ''
    minimum_binding_change = ''
    minimum_pwm_score = ''
    hypothesis = ''
    output_name = ''
    outdir = ''

    opts = []
    args = []

    try:
        opts, args = getopt.getopt(argv, "he:g:a:f:p:b:s:y:n:d:",
                                  ["help", "motif_input_file=", "motif_input_format=", "motif_filter_keywords=", 
                                   "motif_use_pseudocounts=", "motif_background_frequencies=", "motif_output_name=",
                                   "enhancer_dna_alignment_table=", "enhancer_functional_group_table=", 
                                   "tf_affinity_information=", "tf_affinity_files=", "pwm_input=", 
                                   "minimum_binding_change=", "minimum_pwm_score=", "hypothesis=", 
                                   "output_name=", "outdir="])
    except getopt.GetoptError as e:
        print(f"Error parsing arguments: {e}")
        print(helpMessage)
        sys.exit(2)

    # Handle the case where we might have unparsed arguments due to double -p flags
    # Look for file paths that start with /opt/ in the remaining args
    remaining_file_paths = [arg for arg in args if arg.startswith('/opt/') and 'jaspar' in arg.lower()]
    if remaining_file_paths and not pwm_input:
        pwm_input = remaining_file_paths[0]
        print(f"Recovered PWM input file from unparsed arguments: {pwm_input}")

    # Parse arguments
    for opt, arg in opts:
        if opt in ("-h", "--help"):
            print(helpMessage)
            sys.exit()
        # Motif database generation parameters
        elif opt == "--motif_input_file":
            motif_input_file = arg
        elif opt == "--motif_input_format":
            motif_input_format = arg
        elif opt == "--motif_filter_keywords":
            motif_filter_keywords = arg
        elif opt == "--motif_use_pseudocounts":
            motif_use_pseudocounts = arg
        elif opt == "--motif_background_frequencies":
            motif_background_frequencies = arg
        elif opt == "--motif_output_name":
            motif_output_name = arg
        # Compare TF sites across sequences parameters
        elif opt in ("-e", "--enhancer_dna_alignment_table"):
            enhancer_dna_alignment_table = arg
        elif opt in ("-g", "--enhancer_functional_group_table"):
            enhancer_functional_group_table = arg
        elif opt in ("-a", "--tf_affinity_information"):
            tf_affinity_information = arg
        elif opt in ("-f", "--tf_affinity_files"):
            tf_affinity_files = arg
        elif opt in ("-p", "--pwm_input"):
            # Clean up PWM input in case it has flags prepended
            pwm_input = arg
            if pwm_input.startswith('-p'):
                pwm_input = pwm_input[2:]  # Remove '-p' prefix
                print(f"Cleaned PWM input path: {pwm_input}")
        elif opt in ("-b", "--minimum_binding_change"):
            minimum_binding_change = arg
        elif opt in ("-s", "--minimum_pwm_score"):
            minimum_pwm_score = arg
        elif opt in ("-y", "--hypothesis"):
            hypothesis = arg.lower()
        elif opt in ("-n", "--output_name"):
            output_name = arg
        elif opt in ("-d", "--outdir"):
            outdir = arg

    # Debug: print all parsed argument values
    print("Parsed arguments:")
    print(f"  motif_input_file: {motif_input_file}")
    print(f"  motif_input_format: {motif_input_format}")
    print(f"  motif_filter_keywords: {motif_filter_keywords}")
    print(f"  motif_use_pseudocounts: {motif_use_pseudocounts}")
    print(f"  motif_background_frequencies: {motif_background_frequencies}")
    print(f"  motif_output_name: {motif_output_name}")
    print(f"  enhancer_dna_alignment_table: {enhancer_dna_alignment_table}")
    print(f"  enhancer_functional_group_table: {enhancer_functional_group_table}")
    print(f"  tf_affinity_information: {tf_affinity_information}")
    print(f"  tf_affinity_files: {tf_affinity_files}")
    print(f"  pwm_input: {pwm_input}")
    print(f"  minimum_binding_change: {minimum_binding_change}")
    print(f"  minimum_pwm_score: {minimum_pwm_score}")
    print(f"  hypothesis: {hypothesis}")
    print(f"  output_name: {output_name}")
    print(f"  outdir: {outdir}")

    # Check required parameters for analysis
    if enhancer_dna_alignment_table == '':
        print('Must provide list of aligned sequences (-e)')
        sys.exit()
    if enhancer_functional_group_table == '':
        print('Must provide groups (-g)')
        sys.exit()

   
    
    run_motif_generation = bool(motif_input_file and motif_input_format)

    if run_motif_generation:
        print(f"Running motif database generation...")
        print(f"Input file: {motif_input_file}")
        print(f"Input format: {motif_input_format}")

        if motif_output_name == '':
            motif_output_name = 'motifdb.txt'
            print(f"No output name specified, using '{motif_output_name}' in current working directory")
        motif_output_name = os.path.basename(motif_output_name)
        if not motif_output_name.endswith('.txt'):
            motif_output_name = motif_output_name + '.txt'
        print(f"Output file: {motif_output_name}")

        script_dir = os.path.dirname(os.path.abspath(__file__))
        motif_script = os.path.join(script_dir, '..', '02-generateMotifDatabase', '02-generateMotifDatabase.py')
        abs_motif_input_file = os.path.abspath(motif_input_file)

        cmd = [sys.executable, motif_script, 
               '-i', abs_motif_input_file,
               '-f', motif_input_format,
               '-o', motif_output_name]
        if motif_filter_keywords:
            abs_filter_keywords = os.path.abspath(motif_filter_keywords)
            cmd.extend(['-k', abs_filter_keywords])
        if motif_use_pseudocounts:
            cmd.extend(['-p', motif_use_pseudocounts])
        if motif_background_frequencies:
            cmd.extend(['-b', motif_background_frequencies])

        current_dir = os.getcwd()
        try:
            print(f"running in directory: {current_dir} the cmd {cmd}\n")
            result = subprocess.run(cmd, check=True, capture_output=True, text=True, cwd=current_dir)
            print("Motif database generation completed successfully")
            if result.stdout:
                print("Output:", result.stdout)
            if result.stderr:
                print("Stderr:", result.stderr)
            created_file_path = os.path.join(current_dir, motif_output_name)
            if os.path.exists(created_file_path):
                file_size = os.path.getsize(created_file_path)
                print(f"Generated motif database: {created_file_path} (size: {file_size} bytes)")
                if file_size > 0:
                    pwm_input = created_file_path
                    print(f"Using generated motif database: {pwm_input}")
                else:
                    print(f"Error: Generated motif database file {created_file_path} is empty (0 bytes)")
                    sys.exit(1)
            else:
                print(f"Error: Expected motif database file was not created at {created_file_path}")
                sys.exit(1)
        except subprocess.CalledProcessError as e:
            print(f"Error running motif database generation: {e}")
            if e.stderr:
                print("Error details:", e.stderr)
            sys.exit(1)
    else:
        if motif_input_file or motif_input_format or motif_filter_keywords or motif_use_pseudocounts or motif_background_frequencies or motif_output_name:
            print("Note: Some motif generation parameters were provided but motif generation is not running because both motif input file and format are required.")
            print("Proceeding with analysis using existing PWM data (if provided)...")

    # Now run the compareTfSitesAcrossSequencesFromDna analysis
    print(f"Running TF sites comparison across sequences from DNA analysis...")
    print(f"DNA alignment table: {enhancer_dna_alignment_table}")
    print(f"Functional group table: {enhancer_functional_group_table}")
    if pwm_input:
        print(f"PWM input: {pwm_input}")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    analysis_script = os.path.join(script_dir, '05-compareTfSitesAcrossSequencesFromDna.py')

    # Build command using the parsed parameter values
    cmd = [sys.executable, analysis_script]
    
    # Add required parameters
    cmd.extend(['-e', enhancer_dna_alignment_table])
    cmd.extend(['-g', enhancer_functional_group_table])
    
    # Add optional parameters only if they have valid values
    if tf_affinity_information:
        cmd.extend(['-a', tf_affinity_information])
    if tf_affinity_files:
        cmd.extend(['-f', tf_affinity_files])
    
    # Only add PWM input if it's a valid value (not empty and not a flag)
    if pwm_input and not pwm_input.startswith('-'):
        cmd.extend(['-p', pwm_input])
    
    if minimum_binding_change:
        cmd.extend(['-b', minimum_binding_change])
    if minimum_pwm_score:
        cmd.extend(['-s', minimum_pwm_score])
    if hypothesis:
        cmd.extend(['-y', hypothesis])
    if output_name:
        cmd.extend(['-n', output_name])
    if outdir:
        cmd.extend(['-d', outdir])

    current_dir = os.getcwd()
    try:
        print(f"Running command: {' '.join(cmd)}")
        result = subprocess.run(cmd, check=True, capture_output=True, text=True, cwd=current_dir)
        print("TF sites comparison across sequences from DNA analysis completed successfully")
        if result.stdout:
            print("Output:", result.stdout)
        if result.stderr:
            # Send stderr from subprocess to our stderr
            print(result.stderr, file=sys.stderr)
    except subprocess.CalledProcessError as e:
        print(f"Error running TF sites comparison across sequences from DNA analysis: {e}", file=sys.stderr)
        if e.stderr:
            print("Error details:", e.stderr, file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1:])
