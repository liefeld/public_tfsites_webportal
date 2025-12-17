import sys, getopt
import os
import tfsites as tf

helpMessage='''03-annotateAndVisualizeTfSites.py annotates and plots all predicted TF sites in a DNA sequence.'''

def main(argv):
   dna_sequences_to_annotate, tf_information, all_tf_reference_data, plot_dimensions, plot_resolution, region_of_dna_to_visualize, number_of_bases_included_per_plot, tf_sites_in_dna_sequence_table, tf_sites_in_dna_sequence_annotated_image  = '', '', '', '', '', '', '', '', ''
   opts, args = getopt.getopt(argv,"h:d:T:R:p:r:v:n:t:i:",["dna_sequences_to_annotate=", "tf_information=", "all_tf_reference_data=", "plot_dimensions=", "plot_resolution=", "region_of_dna_to_visualize=", "number_of_bases_included_per_plot=", "tf_sites_in_dna_sequence_table=", "tf_sites_in_dna_sequence_annotated_image="]) 

   # define argument results
   for opt, arg in opts:
    if opt == '-h':
         print (helpMessage)
         sys.exit()
    elif opt in ("-d", "--dna_sequences_to_annotate"):
         dna_sequences_to_annotate = arg
    elif opt in ("-T", "--tf_information"):
         tf_information = arg
    elif opt in ("-R", "--all_tf_reference_data"):
         all_tf_reference_data = arg
    elif opt in ("-p", "--plot_dimensions"):
         plot_dimensions = arg
    elif opt in ("-r", "--plot_resolution"):
         plot_resolution = arg
    elif opt in ("-v", "--region_of_dna_to_visualize"):
         region_of_dna_to_visualize = arg
    elif opt in ("-n", "--number_of_bases_included_per_plot"):
         number_of_bases_included_per_plot = arg
    elif opt in ("-t", "--tf_sites_in_dna_sequence_table"):
         tf_sites_in_dna_sequence_table = arg
    elif opt in ("-i", "--tf_sites_in_dna_sequence_annotated_image"):
         tf_sites_in_dna_sequence_annotated_image = arg

    # error messages
   if dna_sequences_to_annotate == '': print('Must specify input file'); sys.exit()
   if all_tf_reference_data == '': print('Must specify all TF reference data files'); sys.exit()
   if tf_sites_in_dna_sequence_table == '': print('Must specify name of output file'); sys.exit()
   if tf_sites_in_dna_sequence_annotated_image == '': print('Must specify name of output image'); sys.exit()

   # other inputs 
   if plot_dimensions == '': 
       plot_dimensions = None
   else:
       split_dims = plot_dimensions.split(',')
       plot_dimensions = (int(split_dims[0]), int(split_dims[1]))

   if plot_resolution == '': plot_resolution = 200

   if region_of_dna_to_visualize == '': 
       region_of_dna_to_visualize = None
   else:
       split_zoom = region_of_dna_to_visualize.split(',')
       region_of_dna_to_visualize = (int(split_zoom[0]), int(split_zoom[1]))

   if number_of_bases_included_per_plot == '': 
       number_of_bases_included_per_plot = None
   else:
       number_of_bases_included_per_plot = int(number_of_bases_included_per_plot)

   # convert tf info to dictionaries 
   if tf_information == '': 
     print('Must specify TF information'); sys.exit()
   else:
     binding_site_definition, binding_site_color, pbm_reference_data, pfm_reference_data = tf.convert_tf_info_to_dicts(tf_information)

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
          for tf_name,pbm_data in pbm_reference_data.items():
               if pbm_data == base_ref_data:
                    pbm_reference_data[tf_name] = ref_data
                    keep_checking = False
                    break 
               
          # check if file is pfm data
          if keep_checking:
               for tf_name,pfm_data in pfm_reference_data.items():
                    if pfm_data == base_ref_data:
                         pfm_reference_data[tf_name] = ref_data
                         break 

   # main function
   tf.annotateAndVisualizeTfSites(dna_sequences_to_annotate, 
                                   binding_site_definition, 
                                   binding_site_color,
                                   pbm_reference_data,
                                   pfm_reference_data,
                                   plot_dimensions,
                                   int(plot_resolution),
                                   region_of_dna_to_visualize,
                                   int(number_of_bases_included_per_plot), 
                                   tf_sites_in_dna_sequence_table, 
                                   tf_sites_in_dna_sequence_annotated_image)

if __name__ == "__main__":
   main(sys.argv[1:])

