import sys, getopt
import os
import pandas as pd
import tfsites as tf

helpMessage='''07-oneMutationOneEffect.py reports the secondary effects of mutations.'''

def main(argv):
   sequence_to_annotate, primary_tf_name, primary_affinity_reference_data, primary_core_binding_site_definition, primary_pwm_data, primary_pwm_minimum_score, primary_snv_effects_to_report, primary_optimization_threshold, primary_suboptimization_threshold, secondary_affinity_information, secondary_affinity_files, secondary_pwm_input, secondary_pwm_minimum_score, secondary_minimum_binding_change, outdir = '','','','','','','','','','','','','','',''
   opts, args = getopt.getopt(argv,"h:s:n:a:c:p:m:e:o:b:A:F:P:M:B:d:",['sequence_to_annotate=', 'primary_tf_name=', 'primary_affinity_reference_data=', 'primary_core_binding_site_definition=', 'primary_pwm_data=', 'primary_pwm_minimum_score=', 'primary_snv_effects_to_report=', 'primary_optimization_threshold=', 'primary_suboptimization_threshold=', 'secondary_affinity_information=', 'secondary_affinity_files=', 'secondary_pwm_input=', 'secondary_pwm_minimum_score=', 'secondary_minimum_binding_change=', 'outdir=']) 

   # define argument results
   for opt, arg in opts:
    if opt == '-h':
         print(helpMessage)
         sys.exit()
    elif opt in ("-s", "--sequence_to_annotate"):
         sequence_to_annotate = arg
    elif opt in ("-n", "--primary_tf_name"):
         primary_tf_name = arg
    elif opt in ("-a", "--primary_affinity_reference_data"):
         primary_affinity_reference_data = arg
    elif opt in ("-c", "--primary_core_binding_site_definition"):
         primary_core_binding_site_definition = arg
    elif opt in ("-p", "--primary_pwm_data"):
         primary_pwm_data = arg
    elif opt in ("-m", "--primary_pwm_minimum_score"):
         primary_pwm_minimum_score = arg
    elif opt in ("-e", "--primary_snv_effects_to_report"):
         primary_snv_effects_to_report = arg
    elif opt in ("-o", "--primary_optimization_threshold"):
         primary_optimization_threshold = arg
    elif opt in ("-b", "--primary_suboptimization_threshold"):
         primary_suboptimization_threshold = arg
    elif opt in ("-A", "--secondary_affinity_information"):
         secondary_affinity_information = arg
    elif opt in ("-F", "--secondary_affinity_files"):
         secondary_affinity_files = arg
    elif opt in ("-P", "--secondary_pwm_input"):
         secondary_pwm_input = arg
    elif opt in ("-M", "--secondary_pwm_minimum_score"):
         secondary_pwm_minimum_score = arg
    elif opt in ("-B", "--secondary_minimum_binding_change"):
         secondary_minimum_binding_change = arg
    elif opt in ("-d", "--outdir"):
         outdir = arg

   # error messages
   if sequence_to_annotate == '': print('Must provide sequence to analyze'); sys.exit()
   if primary_tf_name == '': print('Must specify TF name for SNV analysis'); sys.exit()
   if primary_snv_effects_to_report == '': print('Must specify effect for SNV analysis'); sys.exit()

   # optional inputs
   if primary_affinity_reference_data == '':
       primary_affinity_reference_data = None

   if primary_core_binding_site_definition == '':
       primary_core_binding_site_definition = None

   if primary_pwm_data == '':
       primary_pwm_data = None

   if primary_pwm_minimum_score == '':
       primary_pwm_minimum_score = 0.8
   else:
       primary_pwm_minimum_score = float(primary_pwm_minimum_score)

   if primary_optimization_threshold == '': 
       primary_optimization_threshold = 1.25
   else:
       primary_optimization_threshold = float(primary_optimization_threshold)

   if primary_suboptimization_threshold == '': 
       primary_suboptimization_threshold = 1.25
   else:
       primary_suboptimization_threshold = float(primary_suboptimization_threshold)

   if secondary_affinity_information == '': 
       secondary_affinity_information = None

   if secondary_pwm_input == '': 
       secondary_pwm_input = None

   if secondary_pwm_minimum_score == '': 
       secondary_pwm_minimum_score = None
   else:
       secondary_pwm_minimum_score = float(secondary_pwm_minimum_score)

   if secondary_minimum_binding_change == '': 
       secondary_minimum_binding_change = 0.1
   else:
       secondary_minimum_binding_change = float(secondary_minimum_binding_change)
       
   if outdir == '': 
       outdir = './'

   ###################################################################################################
   # update file names in dict based on tf_affinity_files 
   ###################################################################################################

   # get tf affinity info df
   if secondary_affinity_information is not None: #switched val from '' to None in the section above
     tf_aff_info_df = pd.read_csv(secondary_affinity_information, sep='\t')
     tf_aff_info_df.columns = ['tfname','core','aff-ref']
     tf2data = {}
     for tf_name,curr_data in zip(tf_aff_info_df['tfname'], tf_aff_info_df['aff-ref']):
         tf2data[tf_name] = curr_data
   else:
     tf_aff_info_df = None

   
   # first convert file to list
   if not secondary_affinity_files == "":
     with open(secondary_affinity_files) as data:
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

   tf.perturbTfSiteWithoutSideEffects(seq=sequence_to_annotate,           
                                        primary_tf_name=primary_tf_name,
                                        primary_tf_aff_data=primary_affinity_reference_data,
                                        primary_tf_iupac=primary_core_binding_site_definition,
                                        primary_tf_pwm_data=primary_pwm_data,
                                        primary_tf_min_score=primary_pwm_minimum_score,
                                        primary_snv_effects_to_report=primary_snv_effects_to_report, 
                                        primary_optimization_threshold=primary_optimization_threshold, 
                                        primary_suboptimization_threshold=primary_suboptimization_threshold, 
                                        secondary_tf_aff_df=tf_aff_info_df, #converted to df to account for the gene pattern tf aff files parameter
                                        secondary_pwm_input=secondary_pwm_input, 
                                        secondary_minimum_pwm_score=secondary_pwm_minimum_score, 
                                        secondary_minimum_binding_change=secondary_minimum_binding_change,
                                        out_directory=outdir)

if __name__ == "__main__":
   main(sys.argv[1:]) 
