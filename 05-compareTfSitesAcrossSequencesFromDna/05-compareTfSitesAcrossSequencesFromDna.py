import sys, getopt
import os
import pandas as pd
import tfsites as tf

helpMessage='''05-compareTfSitesAcrossSequences.py reports the differences in binding sites between sequences.'''

def main(argv):
   enhancer_dna_alignment_table, enhancer_functional_group_table, tf_affinity_information, tf_affinity_files, pwm_input, minimum_binding_change, minimum_pwm_score, hypothesis, output_name, outdir= '','','','','','','','','',''
   opts, args = getopt.getopt(argv,"h:e:g:a:f:p:b:s:y:n:d:",["enhancer_dna_alignment_table=", "enhancer_functional_group_table=", "tf_affinity_information=", "tf_affinity_files=",  "pwm_input=", "minimum_binding_change=", "minimum_pwm_score=", "hypothesis=", "output_name=", "outdir="]) 

   # define argument results
   for opt, arg in opts:
    if opt == '-h':
         print(helpMessage)
         sys.exit()
    elif opt in ("-e", "--enhancer_dna_alignment_table"):
         enhancer_dna_alignment_table = arg
    elif opt in ("-g", "--enhancer_functional_group_table"):
         enhancer_functional_group_table = arg
    elif opt in ("-a", "--tf_affinity_information"):
         tf_affinity_information = arg
    elif opt in ("-f", "--tf_affinity_files"):
         tf_affinity_files = arg
    elif opt in ("-p", "--pwm_input"):
         pwm_input = arg
    elif opt in ("-b", "--minimum_binding_change"):
         minimum_binding_change = arg
    elif opt in ("-s", "--minimum_pwm_score"):
         minimum_pwm_score = arg
    elif opt in ("-y", "--hypothesis"):
         hypothesis = arg
    elif opt in ("-n", "--output_name"):
         output_name = arg
    elif opt in ("-d", "--outdir"):
         outdir = arg

   # error messages
   if enhancer_dna_alignment_table == '': print('Must provide list of aligned sequences'); sys.exit()
   if enhancer_functional_group_table == '': print('Must provide groups'); sys.exit()

   # optional inputs
   if tf_affinity_information == '':
       tf_affinity_information = None

   if pwm_input == '':
       pwm_input = None

   if minimum_binding_change == '':
       minimum_binding_change = 0.1
   else:
       minimum_binding_change = float(minimum_binding_change)

   if minimum_pwm_score == '':
       minimum_pwm_score = 0.8
   else:
       minimum_pwm_score = float(minimum_pwm_score)

   if hypothesis == '': 
       hypothesis = 'both'

   if output_name == '': 
       output_name = None
       
   if outdir == '': 
       outdir = './'

   ###################################################################################################
   # update file names in dict based on tf_affinity_files 
   ###################################################################################################

   # get tf affinity info df
   if tf_affinity_information is not None: #switched val from '' to None in the section above
     tf_aff_info_df = pd.read_csv(tf_affinity_information, sep='\t')
     tf_aff_info_df.columns = ['tfname','core','aff-ref']
     tf2data = {}
     for tf_name,curr_data in zip(tf_aff_info_df['tfname'], tf_aff_info_df['aff-ref']):
         tf2data[tf_name] = curr_data
   else:
     tf_aff_info_df = None

   
   # first convert file to list
   if not tf_affinity_files == "":
     with open(tf_affinity_files) as data:
          ref_data_list = [line.rstrip() for line in data]
     
     for ref_data in ref_data_list:
          
          # get base name to match to curr name in file and initiate var to check mapping 
          base_ref_data = os.path.basename(ref_data)

          # check if file is pbm data, discontinue if so
          for tf_name,curr_data in tf2data.items():
              if curr_data == base_ref_data:
                  tf2data[tf_name] = ref_data
                  break

     # reassign column
     new_aff_data_col = []
     for tf_name in tf_aff_info_df['tfname']:
          new_aff_data_col.append(tf2data[tf_name])
     tf_aff_info_df['aff-ref'] = new_aff_data_col

   tf.compare_seqs_wrapper(enhancer_dna_alignment_table=enhancer_dna_alignment_table, 
                              enhancer_functional_group_table=enhancer_functional_group_table, 
                              tf_affinity_information=tf_aff_info_df,
                              pwm_input=pwm_input, 
                              isAlreadyPwm=True, #not used anymore
                              isFraction=False, #not used anymore
                              pseudocounts=False, #not used anymore
                              minimum_binding_change=minimum_binding_change, 
                              minimum_pwm_score=minimum_pwm_score, 
                              hypothesis=hypothesis, 
                              output_name=output_name, 
                              outdir=outdir)

if __name__ == "__main__":
   main(sys.argv[1:]) 
