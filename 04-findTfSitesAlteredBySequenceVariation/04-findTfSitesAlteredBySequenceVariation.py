import sys, getopt
import os
import tfsites as tf

helpMessage='''04-findTfSitesAlteredBySequenceVariation.py creates a visualization showing SNV effects on TF binding sites in a sequence.'''

def main(argv):
   dna_sequences_to_annotate, tf_name, core_binding_site_definition, affinity_reference_data, pwm_data, pwm_minimum_score, snv_effect_type_to_report, affinity_optimization_threshold, affinity_reduction_threshold, plot_resolution, output_image_as_svg, zoom_range, output_name  = '', '', '', '', '', '', '', '', '', '', '', '', ''
   opts, args = getopt.getopt(argv,"h:d:n:r:D:s:p:e:o:b:t:R:z:S:O:",["dna_sequences_to_annotate=", "tf_name=", "core_binding_site_definition=", "affinity_reference_data=", "pwm_data=", "pwm_minimum_score=", "snv_effect_type_to_report=", "affinity_optimization_threshold=", "affinity_reduction_threshold=", "plot_resolution=", "output_image_as_svg=", "zoom_range=", "output_name="]) 

   # define argument results
   for opt, arg in opts:
    if opt == '-h':
         print(helpMessage)
         sys.exit()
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

   # error messages
   if dna_sequences_to_annotate == '': print('Must specify input file'); sys.exit()
   if tf_name == '': print('Must specify TF name for SNV analysis'); sys.exit()
   if output_name == '': print('Must specify base output file name'); sys.exit()

   # optional inputs
   if (core_binding_site_definition == '') or (core_binding_site_definition == 'None'):
       core_binding_site_definition = None

   if (affinity_reference_data == '') or (affinity_reference_data == 'None'):
       affinity_reference_data = None

   if (pwm_data == '') or (pwm_data == 'None'):
       pwm_data = None

   if pwm_minimum_score == '':
       pwm_minimum_score = 0.7
   else:
       pwm_minimum_score = float(pwm_minimum_score)

   if snv_effect_type_to_report == '': snv_effect_type_to_report = 'all' 

   if affinity_optimization_threshold == '': 
       affinity_optimization_threshold = 1
   else:
       affinity_optimization_threshold = float(affinity_optimization_threshold)
       
   if affinity_reduction_threshold == '': 
       affinity_reduction_threshold = 1
   else:
       affinity_reduction_threshold = float(affinity_reduction_threshold)
   
   if plot_resolution == '': 
       plot_resolution = 200
   else:
       plot_resolution = int(plot_resolution)

   if (output_image_as_svg == ''): # or (output_image_as_svg == 'False'): 
       output_image_as_svg = False

   if zoom_range == '':  
       zoom_range = None
   else:
       split_zoom = zoom_range.split('-')
       zoom_range = (int(split_zoom[0]), int(split_zoom[1]))

   tf.findTfSitesAlteredBySequenceVariation(dna_sequences_to_annotate=dna_sequences_to_annotate,
                                            tf_name=tf_name,
                                            tf_binding_site_definition=core_binding_site_definition,
                                            tf_aff_data=affinity_reference_data,
                                            tf_pwm_data=pwm_data,
                                            tf_min_score=pwm_minimum_score,
                                            snv_effects_to_report=snv_effect_type_to_report,
                                            #  plot_denovo_sites=plot_denovo_sites,
                                            optimization_threshold=affinity_optimization_threshold,
                                            suboptimization_threshold=affinity_reduction_threshold,
                                            #  only_snv_table=True, #fixed value
                                            plot_resolution=plot_resolution,
                                            output_svg=output_image_as_svg,
                                            zoom_range=zoom_range,
                                            output_name=output_name)

if __name__ == "__main__":
   main(sys.argv[1:]) 