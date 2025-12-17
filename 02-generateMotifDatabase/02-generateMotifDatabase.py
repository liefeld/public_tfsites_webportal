import sys, getopt
import tfsites as tf 

print(f"   ======   =====   DEBUG - GenerateMotifDatabase Script   =====   =====   ")

helpMessage='''02-generateMotifDatabase.py will output a subset of the input matrices with headers that contain the keyword(s) provided in the keyword list.

  -i --input_file                               File containing matrix data
  -f --input_format                             Specifiy whether input file contains PFMs or PWMs
  -k --filter_keywords                          File containing a list of keywords used to filter PFMs
  -p --use_pseudocounts_to_calculate_score      Whether to use pseudocounts
  -b --background_nucleotide_frequencies        Background frequency for each nucleotide (comma-separated string in order of ATGC)
  -o --output_name                              Name of output file'''

def main(argv):
    print("DEBUG: Starting main() function")
    input_file, input_format, filter_keywords, use_pseudocounts_to_calculate_score, background_nucleotide_frequencies, output_name = '', '', '', '', '', ''
    
    print(f"DEBUG: Parsing command line arguments: {argv}")
    opts, args = getopt.getopt(argv,"h:i:f:k:p:b:o:",["input_file=", "input_format=", "filter_keywords=", "use_pseudocounts_to_calculate_score=", "background_nucleotide_frequencies=", "output_name="])
    print(f"DEBUG: Parsed opts: {opts}, args: {args}")
    
    # define argument results
    for opt, arg in opts:
        print(f"DEBUG: Processing option {opt} with argument {arg}")
        if opt == '-h':
            print(helpMessage)
            sys.exit()
        elif opt in ("-i", "--input_file"):
            input_file = arg
        elif opt in ("-f", "--input_format"):
            input_format = arg
        elif opt in ("-k", "--filter_keywords"):
            filter_keywords = arg
        elif opt in ("-p", "--use_pseudocounts_to_calculate_score"):
            use_pseudocounts_to_calculate_score = arg
        elif opt in ("-b", "--background_nucleotide_frequencies"):
            background_nucleotide_frequencies = arg
        elif opt in ("-o", "--output_name"):
            output_name = arg

    print(f"DEBUG: Parsed arguments - input_file: {input_file}, input_format: {input_format}, filter_keywords: {filter_keywords}")
    
    # error messages
    if input_file == '': 
        print('Must specify name of JASPAR file containing multiple PFMs'); 
        sys.exit()
    if input_format == '': 
        print('Must specify whether the input format is PFM or PWM'); 
        sys.exit()
    if output_name == '': 
        print('Must specify output file name'); 
        sys.exit()

    print("DEBUG: All required arguments provided, processing optional inputs")
    
    # optional inputs
    if (filter_keywords == '') or (filter_keywords == 'None'): 
        filter_keywords = None
        print("DEBUG: No filter keywords provided")
    else:
        print(f"DEBUG: Filter keywords file: {filter_keywords}")
        
    if (use_pseudocounts_to_calculate_score == ''): 
        use_pseudocounts_to_calculate_score = False
    if (background_nucleotide_frequencies == ''): 
        background_nucleotide_frequencies = {'A':0.25, 'C':0.25, 'G':0.25, 'T':0.25}
    else:
        background_nucleotide_frequencies = {nt:float(freq) for nt,freq in zip('ATCG', background_nucleotide_frequencies.split(','))}

    print(f"DEBUG: Final parameters:")
    print(f"  - input_file: {input_file}")
    print(f"  - input_format: {input_format}")
    print(f"  - filter_keywords: {filter_keywords}")
    print(f"  - use_pseudocounts: {use_pseudocounts_to_calculate_score}")
    print(f"  - background_frequencies: {background_nucleotide_frequencies}")
    print(f"  - output_name: {output_name}")
    
    print("DEBUG: About to call tf.generateMotifDatabase()")
    
    tf.generateMotifDatabase(input=input_file,
                            input_format=input_format,
                            keywords_file=filter_keywords, 
                            pseudocounts=use_pseudocounts_to_calculate_score, 
                            background_frequencies=background_nucleotide_frequencies,
                            output_name=output_name)
    
    print("DEBUG: tf.generateMotifDatabase() completed successfully")

if __name__ == "__main__":
    print("DEBUG: Script started")
    main(sys.argv[1:])
    print("DEBUG: Script completed")
