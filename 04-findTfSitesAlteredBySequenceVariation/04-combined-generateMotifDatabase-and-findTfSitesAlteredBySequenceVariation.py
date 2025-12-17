#!/usr/bin/env python3

import sys, getopt
import os
import subprocess

helpMessage='''04-combined-generateMotifDatabase-and-findTfSitesAlteredBySequenceVariation.py combines the functionality of 02-generateMotifDatabase and 04-findTfSitesAlteredBySequenceVariation.

If motif database generation parameters are provided, it will first run 02-generateMotifDatabase.py and use its output as the pwm_data for 04-findTfSitesAlteredBySequenceVariation.py.
If motif database generation parameters are not provided, it will run 04-findTfSitesAlteredBySequenceVariation.py directly.

MOTIF DATABASE GENERATION PARAMETERS (optional - if any are provided, motif database generation will run):
  --motif_input_file                            File containing matrix data for motif database generation
  --motif_input_format                          Specify whether input file contains PFMs or PWMs
  --motif_filter_keywords                       File containing a list of keywords used to filter PFMs
  --motif_use_pseudocounts                      Whether to use pseudocounts (default: False)
  --motif_background_frequencies                Background frequency for each nucleotide (comma-separated string in order of ATGC)
  --motif_output_name                           Name of motif database output file (if not provided, temporary file will be used)

FIND TF SITES ALTERED BY SEQUENCE VARIATION PARAMETERS (required for analysis):
  -d --dna_sequences_to_annotate                DNA sequences file to annotate (required)
  -n --tf_name                                  TF name
  -D --core_binding_site_definition             Core binding site definition
  -r --affinity_reference_data                  Affinity reference data
  -p --pwm_data                                 PWM data (will be overridden if motif generation runs)
  -s --pwm_minimum_score                        PWM minimum score threshold
  -e --snv_effect_type_to_report                SNV effect type to report
  -o --affinity_optimization_threshold          Affinity optimization threshold
  -b --affinity_reduction_threshold             Affinity reduction threshold
  -R --plot_resolution                          Plot resolution
  -S --output_image_as_svg                      Output image as SVG format
  -z --zoom_range                               Zoom range (format: start-end)
  -O --output_name                              Base output file name (required)
  -h --help                                     Show this help message'''

def main(argv):
    # Motif database generation parameters (prefixed with motif_)
    motif_input_file = ''
    motif_input_format = ''
    motif_filter_keywords = ''
    motif_use_pseudocounts = ''
    motif_background_frequencies = ''
    motif_output_name = ''

    # Find TF sites altered by sequence variation parameters
    dna_sequences_to_annotate = ''
    tf_name = ''
    core_binding_site_definition = ''
    affinity_reference_data = ''
    pwm_data = ''
    pwm_minimum_score = ''
    snv_effect_type_to_report = ''
    affinity_optimization_threshold = ''
    affinity_reduction_threshold = ''
    plot_resolution = ''
    output_image_as_svg = ''
    zoom_range = ''
    output_name = ''

    opts = []
    args = []

    try:
        opts, args = getopt.getopt(argv, "hd:n:D:r:p:s:e:o:b:R:S:z:O:",
                                  ["help", "motif_input_file=", "motif_input_format=", "motif_filter_keywords=", 
                                   "motif_use_pseudocounts=", "motif_background_frequencies=", "motif_output_name=",
                                   "dna_sequences_to_annotate=", "tf_name=", "core_binding_site_definition=", "affinity_reference_data=", 
                                   "pwm_data=", "pwm_minimum_score=", "snv_effect_type_to_report=", "affinity_optimization_threshold=", 
                                   "affinity_reduction_threshold=", "plot_resolution=", "output_image_as_svg=", "zoom_range=", "output_name="])
    except getopt.GetoptError as e:
        print(f"Error parsing arguments: {e}")
        print(helpMessage)
        sys.exit(2)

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
        # Find TF sites altered by sequence variation parameters
        elif opt in ("-d", "--dna_sequences_to_annotate"):
            dna_sequences_to_annotate = arg
        elif opt in ("-n", "--tf_name"):
            tf_name = arg
        elif opt in ("-D", "--core_binding_site_definition"):
            core_binding_site_definition = arg
        elif opt in ("-r", "--affinity_reference_data"):
            affinity_reference_data = arg
        elif opt in ("-p", "--pwm_data"):
            pwm_data = arg
        elif opt in ("-s", "--pwm_minimum_score"):
            pwm_minimum_score = arg
        elif opt in ("-e", "--snv_effect_type_to_report"):
            snv_effect_type_to_report = arg
        elif opt in ("-o", "--affinity_optimization_threshold"):
            affinity_optimization_threshold = arg
        elif opt in ("-b", "--affinity_reduction_threshold"):
            affinity_reduction_threshold = arg
        elif opt in ("-R", "--plot_resolution"):
            plot_resolution = arg
        elif opt in ("-S", "--output_image_as_svg"):
            output_image_as_svg = arg
        elif opt in ("-z", "--zoom_range"):
            zoom_range = arg
        elif opt in ("-O", "--output_name"):
            output_name = arg

    # Debug: print all parsed argument values
    print("Parsed arguments:")
    print(f"  motif_input_file: {motif_input_file}")
    print(f"  motif_input_format: {motif_input_format}")
    print(f"  motif_filter_keywords: {motif_filter_keywords}")
    print(f"  motif_use_pseudocounts: {motif_use_pseudocounts}")
    print(f"  motif_background_frequencies: {motif_background_frequencies}")
    print(f"  motif_output_name: {motif_output_name}")
    print(f"  dna_sequences_to_annotate: {dna_sequences_to_annotate}")
    print(f"  tf_name: {tf_name}")
    print(f"  core_binding_site_definition: {core_binding_site_definition}")
    print(f"  affinity_reference_data: {affinity_reference_data}")
    print(f"  pwm_data: {pwm_data}")
    print(f"  pwm_minimum_score: {pwm_minimum_score}")
    print(f"  snv_effect_type_to_report: {snv_effect_type_to_report}")
    print(f"  affinity_optimization_threshold: {affinity_optimization_threshold}")
    print(f"  affinity_reduction_threshold: {affinity_reduction_threshold}")
    print(f"  plot_resolution: {plot_resolution}")
    print(f"  output_image_as_svg: {output_image_as_svg}")
    print(f"  zoom_range: {zoom_range}")
    print(f"  output_name: {output_name}")

    # Check required parameters for analysis
    if dna_sequences_to_annotate == '':
        print('Must specify DNA sequences file to annotate (-d)')
        sys.exit()
    if output_name == '':
        print('Must specify base output file name (-O)')
        sys.exit()

    # Determine if we need to run motif database generation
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
                # Send stderr from subprocess to our stderr
                print(result.stderr, file=sys.stderr)
            created_file_path = os.path.join(current_dir, motif_output_name)
            if os.path.exists(created_file_path):
                file_size = os.path.getsize(created_file_path)
                print(f"Generated motif database: {created_file_path} (size: {file_size} bytes)")
                if file_size > 0:
                    pwm_data = created_file_path
                    print(f"Using generated motif database: {pwm_data}")
                else:
                    print(f"Error: Generated motif database file {created_file_path} is empty (0 bytes)", file=sys.stderr)
                    sys.exit(1)
            else:
                print(f"Error: Expected motif database file was not created at {created_file_path}", file=sys.stderr)
                sys.exit(1)
        except subprocess.CalledProcessError as e:
            print(f"Error running motif database generation: {e}", file=sys.stderr)
            if e.stderr:
                print("Error details:", e.stderr, file=sys.stderr)
            sys.exit(1)
    else:
        if motif_input_file or motif_input_format or motif_filter_keywords or motif_use_pseudocounts or motif_background_frequencies or motif_output_name:
            print("Note: Some motif generation parameters were provided but motif generation is not running because both motif input file and format are required.")
            print("Proceeding with analysis using existing PWM data (if provided)...")

    # Now run the findTfSitesAlteredBySequenceVariation analysis
    print(f"Running TF sites altered by sequence variation analysis...")
    print(f"DNA sequences: {dna_sequences_to_annotate}")
    print(f"Output name: {output_name}")
    if pwm_data:
        print(f"Motif database: {pwm_data}")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    analysis_script = os.path.join(script_dir, '04-findTfSitesAlteredBySequenceVariation.py')

    # Filter out motif generation options from sys.argv before calling the analysis script
    motif_options = [
        '--motif_input_file', '--motif_input_format', '--motif_filter_keywords',
        '--motif_use_pseudocounts', '--motif_background_frequencies', '--motif_output_name'
    ]
    filtered_argv = []
    skip_next = False
    for i, arg in enumerate(argv):
        if skip_next:
            skip_next = False
            continue
        if any(arg.startswith(opt) for opt in motif_options):
            # If the option and value are separate, skip the next arg as well
            if '=' not in arg and (i + 1) < len(argv) and not argv[i+1].startswith('-'):
                skip_next = True
            continue
        filtered_argv.append(arg)

    cmd = [sys.executable, analysis_script]
    # Use filtered_argv for only analysis options
    cmd.extend(filtered_argv)
    
    # If pwm_data was set from motif generation or provided, make sure it's passed to the analysis script
    if pwm_data:
        # Check if -p or --pwm_data is already in the filtered_argv
        has_pwm_arg = False
        for i, arg in enumerate(filtered_argv):
            if arg in ('-p', '--pwm_data'):
                has_pwm_arg = True
                break
        if not has_pwm_arg:
            cmd.extend(['-p', pwm_data])

    current_dir = os.getcwd()
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True, cwd=current_dir)
        print("TF sites altered by sequence variation analysis completed successfully")
        if result.stdout:
            print("Output:", result.stdout)
        if result.stderr:
            # Send stderr from subprocess to our stderr
            print(result.stderr, file=sys.stderr)
    except subprocess.CalledProcessError as e:
        print(f"Error running TF sites altered by sequence variation analysis: {e}", file=sys.stderr)
        if e.stderr:
            print("Error details:", e.stderr, file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1:])
