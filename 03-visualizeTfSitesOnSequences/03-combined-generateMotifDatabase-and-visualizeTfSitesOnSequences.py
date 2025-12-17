#!/usr/bin/env python3

import sys, getopt
import os
import subprocess
import tempfile

helpMessage='''03-combined-generateMotifDatabase-and-visualizeTfSitesOnSequences.py combines the functionality of 02-generateMotifDatabase and 03-visualizeTfSitesOnSequences.

If motif database generation parameters are provided, it will first run 02-generateMotifDatabase.py and use its output as the batch_motif_input_file for 03-visualizeTfSitesOnSequences.py.
If motif database generation parameters are not provided, it will run 03-visualizeTfSitesOnSequences.py directly.

MOTIF DATABASE GENERATION PARAMETERS (optional - if any are provided, motif database generation will run):
  --motif_input_file                            File containing matrix data for motif database generation
  --motif_input_format                          Specify whether input file contains PFMs or PWMs
  --motif_filter_keywords                       File containing a list of keywords used to filter PFMs
  --motif_use_pseudocounts                      Whether to use pseudocounts (default: False)
  --motif_background_frequencies                Background frequency for each nucleotide (comma-separated string in order of ATGC)
  --motif_output_name                           Name of motif database output file (if not provided, temporary file will be used)

VISUALIZATION PARAMETERS (required for visualization):
  -d --dna_sequences_to_annotate                DNA sequences file to annotate (required)
  -t --tf_affinity_information                  TF affinity information file
  -R --tf_affinity_files                        TF affinity files list
  -p --batch_motif_input_file                   Batch motif input file (will be overridden if motif generation runs)
  -m --pwm_minimum_score                        PWM minimum score threshold
  -c --pwm_binding_site_color                   PWM binding site color
  -s --output_image_as_svg                      Output image as SVG format
  -r --plot_resolution                          Plot resolution
  -z --zoom_range                               Zoom range (format: start-end)
  -o --output_name                              Base output file name (required)
  -h --help                                     Show this help message'''

def main(argv):
    # Initialize all parameters
    # Motif database generation parameters (prefixed with motif_)
    motif_input_file = ''
    motif_input_format = ''
    motif_filter_keywords = ''
    motif_use_pseudocounts = ''
    motif_background_frequencies = ''
    motif_output_name = ''
    
    # Visualization parameters
    dna_sequences_to_annotate = ''
    tf_affinity_information = ''
    tf_affinity_files = ''
    batch_motif_input_file = ''
    pwm_minimum_score = ''
    pwm_binding_site_color = ''
    output_image_as_svg = ''
    plot_resolution = ''
    zoom_range = ''
    output_name = ''
    
    # Initialize opts to avoid warning
    opts = []
    args = []
    
    try:
        opts, args = getopt.getopt(argv,"hd:t:R:p:m:c:s:r:z:o:",
                                  ["help", "motif_input_file=", "motif_input_format=", "motif_filter_keywords=", 
                                   "motif_use_pseudocounts=", "motif_background_frequencies=", "motif_output_name=",
                                   "dna_sequences_to_annotate=", "tf_affinity_information=", "tf_affinity_files=", 
                                   "batch_motif_input_file=", "pwm_minimum_score=", "pwm_binding_site_color=", 
                                   "output_image_as_svg=", "plot_resolution=", "zoom_range=", "output_name="])
    except getopt.GetoptError as e:
        print(f"Error parsing arguments: {e}")
        print(helpMessage)
        sys.exit(2)
    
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
        # Visualization parameters
        elif opt in ("-d", "--dna_sequences_to_annotate"):
            dna_sequences_to_annotate = arg
        elif opt in ("-t", "--tf_affinity_information"):
            tf_affinity_information = arg
        elif opt in ("-R", "--tf_affinity_files"):
            tf_affinity_files = arg
        elif opt in ("-p", "--batch_motif_input_file"):
            batch_motif_input_file = arg
        elif opt in ("-m", "--pwm_minimum_score"):
            pwm_minimum_score = arg
        elif opt in ("-c", "--pwm_binding_site_color"):
            pwm_binding_site_color = arg
        elif opt in ("-s", "--output_image_as_svg"):
            output_image_as_svg = arg
        elif opt in ("-r", "--plot_resolution"):
            plot_resolution = arg
        elif opt in ("-z", "--zoom_range"):
            zoom_range = arg
        elif opt in ("-o", "--output_name"):
            output_name = arg
    
    # Check required parameters for visualization
    if dna_sequences_to_annotate == '':
        print('Must specify DNA sequences file to annotate (-d)')
        sys.exit()
    if output_name == '':
        print('Must specify base output file name (-o)')
        sys.exit()
    
    # Determine if we need to run motif database generation
    # Only trigger motif generation if essential parameters (input file and format) are provided
    run_motif_generation = bool(motif_input_file and motif_input_format)
    
    # If running motif generation, validate required parameters
    if run_motif_generation:
        print(f"Running motif database generation...")
        print(f"Input file: {motif_input_file}")
        print(f"Input format: {motif_input_format}")
        
        # If no motif output name specified, create a temporary file
        if motif_output_name == '':
            # Just use a simple filename in the current working directory
            motif_output_name = 'motifdb.txt'
            print(f"No output name specified, using '{motif_output_name}' in current working directory")
        
        # Ensure motif_output_name is just a filename (no path)
        motif_output_name = os.path.basename(motif_output_name)
        if not motif_output_name.endswith('.txt'):
            motif_output_name = motif_output_name + '.txt'
        
        print(f"Output file: {motif_output_name}")
        
        # Build command for 02-generateMotifDatabase.py
        script_dir = os.path.dirname(os.path.abspath(__file__))
        motif_script = os.path.join(script_dir, '..', '02-generateMotifDatabase', '02-generateMotifDatabase.py')
        
        # Use absolute paths for input files
        abs_motif_input_file = os.path.abspath(motif_input_file)
        
        print(f"=== PRE-EXECUTION DEBUG INFO ===")
        print(f"Script directory: {script_dir}")
        print(f"Motif script path: {motif_script}")
        print(f"Current working directory: {os.getcwd()}")
        print(f"Input file (absolute): {abs_motif_input_file}")
        print(f"Input file exists: {os.path.exists(abs_motif_input_file)}")
        print(f"Output filename: {motif_output_name}")
        
        cmd = [sys.executable, motif_script, 
               '-i', abs_motif_input_file,
               '-f', motif_input_format,
               '-o', motif_output_name]  # Use just the filename
        
        if motif_filter_keywords:
            abs_filter_keywords = os.path.abspath(motif_filter_keywords)
            print(f"Filter keywords file: {abs_filter_keywords}")
            print(f"Filter keywords exists: {os.path.exists(abs_filter_keywords)}")
            cmd.extend(['-k', abs_filter_keywords])
        if motif_use_pseudocounts:
            cmd.extend(['-p', motif_use_pseudocounts])
        if motif_background_frequencies:
            cmd.extend(['-b', motif_background_frequencies])
        
        print(f"Running command: {' '.join(cmd)}")
        print(f"=== END PRE-EXECUTION DEBUG INFO ===")
        
        # Run motif database generation in current working directory
        try:
            # Run in current working directory
            current_dir = os.getcwd()
            print(f"running in directory: {current_dir} the cmd {cmd}\n")
            result = subprocess.run(cmd, check=True, capture_output=True, text=True, cwd=current_dir)
            print("Motif database generation completed successfully")
            if result.stdout:
                print("Output:", result.stdout)
            if result.stderr:
                print("Stderr:", result.stderr)
                
            # The file should now be created in the current working directory
            # The file should now be created in the current working directory
            created_file_path = os.path.join(current_dir, motif_output_name)
            
            print(f"=== POST-EXECUTION DEBUG INFO ===")
            print(f"Expected created file: {created_file_path}")
            print(f"File exists: {os.path.exists(created_file_path)}")
            
            if os.path.exists(created_file_path):
                file_size = os.path.getsize(created_file_path)
                print(f"File size: {file_size} bytes")
            
            # List all files in the current working directory
            print(f"All files in current working directory ({current_dir}):")
            try:
                all_files = os.listdir(current_dir)
                for f in sorted(all_files):
                    full_path = os.path.join(current_dir, f)
                    if os.path.isfile(full_path):
                        size = os.path.getsize(full_path)
                        print(f"  {f} (size: {size} bytes)")
                    else:
                        print(f"  {f} (directory)")
            except Exception as e:
                print(f"  Error listing directory: {e}")
            
            print(f"=== END POST-EXECUTION DEBUG INFO ===")
                
            # Verify the file was actually created and has content
            if os.path.exists(created_file_path):
                file_size = os.path.getsize(created_file_path)
                print(f"Generated motif database: {created_file_path} (size: {file_size} bytes)")
                if file_size > 0:
                    # Use the generated file directly (it's already in the current working directory)
                    batch_motif_input_file = created_file_path
                    print(f"Using generated motif database: {batch_motif_input_file}")
                else:
                    print(f"Error: Generated motif database file {created_file_path} is empty (0 bytes)")
                    sys.exit(1)
            else:
                print(f"Error: Expected motif database file was not created at {created_file_path}")
                sys.exit(1)

        except subprocess.CalledProcessError as e:
            print(f"Error running motif database generation: {e}")
            print("Error details:", e.stderr)
            sys.exit(1)
    else:
        # If motif generation parameters are provided but incomplete, just ignore them
        if motif_input_file or motif_input_format or motif_filter_keywords or motif_use_pseudocounts or motif_background_frequencies or motif_output_name:
            print("Note: Some motif generation parameters were provided but motif generation is not running because both motif input file and format are required.")
            print("Proceeding with visualization using existing batch motif input file (if provided)...")

    # Now run the visualization
    print(f"Running TF sites visualization...")
    print(f"DNA sequences: {dna_sequences_to_annotate}")
    print(f"Output name: {output_name}")
    if batch_motif_input_file:
        print(f"Motif database: {batch_motif_input_file}")
    
    # Build command for 03-visualizeTfSitesOnSequences.py
    script_dir = os.path.dirname(os.path.abspath(__file__))
    viz_script = os.path.join(script_dir, '03-visualizeTfSitesOnSequences.py')

    # Ensure output_name is just a filename (no path)
    output_name = os.path.basename(output_name)

    cmd = [sys.executable, viz_script,
           '-d', dna_sequences_to_annotate,
           '-o', output_name]
    
    if tf_affinity_information:
        cmd.extend(['-t', tf_affinity_information])
    if tf_affinity_files:
        cmd.extend(['-R', tf_affinity_files])
    if batch_motif_input_file:
        cmd.extend(['-p', batch_motif_input_file])
    if pwm_minimum_score:
        cmd.extend(['-m', pwm_minimum_score])
    if pwm_binding_site_color:
        cmd.extend(['-c', pwm_binding_site_color])
    if output_image_as_svg:
        cmd.extend(['-s', output_image_as_svg])
    if plot_resolution:
        cmd.extend(['-r', plot_resolution])
    if zoom_range:
        cmd.extend(['-z', zoom_range])
    
    # Run visualization in current working directory
    try:
        # Run in current working directory (not script directory)
        current_dir = os.getcwd()
        result = subprocess.run(cmd, check=True, capture_output=True, text=True, cwd=current_dir)
        print("TF sites visualization completed successfully")
        if result.stdout:
            print("Output:", result.stdout)
        if result.stderr:
            # Send stderr from subprocess to our stderr
            print(result.stderr, file=sys.stderr)
    except subprocess.CalledProcessError as e:
        print(f"Error running TF sites visualization: {e}", file=sys.stderr)
        print("Error details:", e.stderr, file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1:])
