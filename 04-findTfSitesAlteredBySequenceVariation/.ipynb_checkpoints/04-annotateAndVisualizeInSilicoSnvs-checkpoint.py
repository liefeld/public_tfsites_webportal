import sys, getopt
import os
import tfsites as tf

helpMessage='''04-annotateAndVisualizeInSilicoSnvs.py creates a visualization showing all TF binding sites in a sequence'''

def main(argv):
   dna_sequences_to_annotate, binding_site_definition_for_snv_analysis, pbm_or_pwm_reference_data_for_snv_analysis, tf_information_for_plotting, all_tf_reference_data, out_image_format, snv_effects_to_report, plot_denovo_sites, optimization_threshold, suboptimization_threshold, plot_dimensions, plot_resolution, zoom_range, window_size, out_directory  = '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''
   opts, args = getopt.getopt(argv,"h:d:s:a:T:R:O:e:n:o:b:m:l:z:w:D:",["dna_sequences_to_annotate=", "binding_site_definition_for_snv_analysis=", "pbm_or_pwm_reference_data_for_snv_analysis=", "tf_information_for_plotting=", "all_tf_reference_data=", "out_image_format=", "snv_effects_to_report=", "plot_denovo_sites=", "optimization_threshold=", "suboptimization_threshold=", "plot_dimensions=", "plot_resolution=", "zoom_range=", "window_size=", "out_directory="]) 

   # define argument results 
   for opt, arg in opts:
    if opt == '-h':
         print(helpMessage)
         sys.exit()
    elif opt in ("-d", "--dna_sequences_to_annotate"):
         dna_sequences_to_annotate = arg
    elif opt in ("-s", "--binding_site_definition_for_snv_analysis"):
         binding_site_definition_for_snv_analysis = arg
    elif opt in ("-a", "--pbm_or_pwm_reference_data_for_snv_analysis"):
         pbm_or_pwm_reference_data_for_snv_analysis = arg
    elif opt in ("-T", "--tf_information_for_plotting"):
         tf_information_for_plotting = arg
    elif opt in ("-R", "--all_tf_reference_data"):
         all_tf_reference_data = arg
    elif opt in ("-O", "--out_image_format"):
         out_image_format = arg
    elif opt in ("-e", "--snv_effects_to_report"):
         snv_effects_to_report = arg
    elif opt in ("-n", "--plot_denovo_sites"):
         plot_denovo_sites = arg
    elif opt in ("-o", "--optimization_threshold"):
         optimization_threshold = arg
    elif opt in ("-b", "--suboptimization_threshold"):
         suboptimization_threshold = arg
    elif opt in ("-m", "--plot_dimensions"):
         plot_dimensions = arg
    elif opt in ("-l", "--plot_resolution"):
         plot_resolution = arg
    elif opt in ("-z", "--zoom_range"):
         zoom_range = arg
    elif opt in ("-w", "--window_size"):
         window_size = arg
    elif opt in ("-D", "--out_directory"):
         out_directory = arg

   # error messages
   if dna_sequences_to_annotate == '': print('Must specify input file'); sys.exit()
   if binding_site_definition_for_snv_analysis == '': print('Must specify binding site definition for SNV analysis'); sys.exit()
   if pbm_or_pwm_reference_data_for_snv_analysis == '': print('Must specify reference data for SNV analysis'); sys.exit()
   if out_image_format == '': print('Must specify output image format'); sys.exit()

   # optional inputs
   if snv_effects_to_report == '': snv_effects_to_report = 'all' 
   if plot_denovo_sites == '': plot_denovo_sites = False
   if optimization_threshold == '': optimization_threshold = 1
   if suboptimization_threshold == '': suboptimization_threshold = 1
   if out_directory == '': out_directory = './'

   if plot_dimensions == '': 
       plot_dimensions = None
   else:
       split_dims = plot_dimensions.split(',')
       plot_dimensions = (int(split_dims[0]), int(split_dims[1]))

   if plot_resolution == '': plot_resolution = 200

   if zoom_range == '':  
       zoom_range = None
   else:
       split_zoom = zoom_range.split(',')
       zoom_range = (int(split_zoom[0]), int(split_zoom[1]))

   if window_size == '':
       window_size = None
   else:
       window_size = int(window_size)

   # convert tf info to dictionaries 
   if tf_information_for_plotting == '': 
     print('Must specify TF information'); sys.exit()
   else:
     binding_site_definition_for_plotting, binding_site_color_for_plotting, pbm_reference_data_for_plotting, pfm_reference_data_for_plotting = tf.convert_tf_info_to_dicts(tf_information_for_plotting)

   ###################################################################################################
   # update file names in dict based on all_tf_reference_data 
   ###################################################################################################

   # first convert file to list
   if not all_tf_reference_data == "":
     with open(all_tf_reference_data) as data:
          ref_data_list = [line.rstrip() for line in data]
     
     for ref_data in ref_data_list:
          
          # get base name to match to curr name in file and initiate var to check mapping 
          base_ref_data = os.path.basename(ref_data)
          keep_checking = True

          # check if file is pbm data, discontinue if so
          for tf_name,pbm_data in pbm_reference_data_for_plotting.items():
               if pbm_data == base_ref_data:
                    pbm_reference_data_for_plotting[tf_name] = ref_data
                    keep_checking = False
                    break 
               
          # check if file is pfm data
          if keep_checking:
               for tf_name,pfm_data in pfm_reference_data_for_plotting.items():
                    if pfm_data == base_ref_data:
                         pfm_reference_data_for_plotting[tf_name] = ref_data
                         break 

   tf.annotateAndVisualizeInSilicoSnvs(dna_sequences_to_annotate, 
                                        binding_site_definition_for_snv_analysis,
                                        pbm_or_pwm_reference_data_for_snv_analysis,
                                        binding_site_definition_for_plotting,
                                        binding_site_color_for_plotting,
                                        out_image_format,
                                        snv_effects_to_report,
                                        pbm_reference_data_for_plotting,
                                        pfm_reference_data_for_plotting,
                                        plot_denovo_sites,
                                        float(optimization_threshold),
                                        float(suboptimization_threshold),
                                        plot_dimensions,
                                        int(plot_resolution),
                                        zoom_range,
                                        window_size,
                                        out_directory)

if __name__ == "__main__":
   main(sys.argv[1:]) 