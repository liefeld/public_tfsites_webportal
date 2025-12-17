import sys, getopt
import os
import tfsites as tf

helpMessage='''03-visualizeTfSitesOnSequences.py annotates and plots all predicted TF sites in a DNA sequence.'''

def main(argv):
   dna_sequences_to_annotate, tf_affinity_information, tf_affinity_files, batch_motif_input_file, pwm_minimum_score, pwm_binding_site_color, output_image_as_svg, plot_resolution, zoom_range, output_name = '', '', '', '', '', '', '', '', '', ''
   opts, args = getopt.getopt(argv,"h:d:t:R:p:m:c:r:s:z:o:",["dna_sequences_to_annotate=", "tf_affinity_information=", "tf_affinity_files=", "batch_motif_input_file=", "pwm_minimum_score", "pwm_binding_site_color", "output_image_as_svg=", "plot_resolution=", "zoom_range=", "output_name="]) 

   # define argument results
   for opt, arg in opts:
    if opt == '-h':
         print (helpMessage)
         sys.exit()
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

    # error messages for mandatory inputs
   if dna_sequences_to_annotate == '': print('Must specify input file'); sys.exit()
   if output_name == '': print('Must specify base output file name'); sys.exit()

   # convert tf info to dictionaries 
   if tf_affinity_information != '': 
     tf2color, tf2iupac, tf2data, tf2minaff = tf.convert_tf_info_to_dicts(tf_affinity_information)
   else:
     tf2color, tf2iupac, tf2data, tf2minaff = {}, {}, {}, {}

   # other inputs 
   if (batch_motif_input_file == '') or (batch_motif_input_file == 'None'):
       batch_motif_input_file = None

   if pwm_minimum_score == '':
       pwm_minimum_score = 0.7
   else:
       pwm_minimum_score = float(pwm_minimum_score)

   if pwm_binding_site_color == '':
       pwm_binding_site_color = 'grey'

   if (output_image_as_svg == ''): # or (output_image_as_svg == 'False'): 
       output_image_as_svg = False

   if plot_resolution == '': 
       plot_resolution = 200
   else:
       plot_resolution = int(plot_resolution)

   if (zoom_range == '') or (zoom_range == 'None'): 
       zoom_range = None
   else:
       split_zoom = zoom_range.split('-')
       zoom_range = (int(split_zoom[0]), int(split_zoom[1]))

   ###################################################################################################
   # update file names in dict based on tf_affinity_files 
   ###################################################################################################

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

   # main function
   tf.visualizeTfSitesOnSequences(dna_sequences_to_annotate=dna_sequences_to_annotate, 
                                  binding_site_color=tf2color, 
                                  binding_site_definition=tf2iupac,  
                                  binding_site_reference_data=tf2data, 
                                  binding_site_min_aff=tf2minaff, 
                                  pwm_reference_data=batch_motif_input_file, 
                                  pwm_min_score=pwm_minimum_score, 
                                  pwm_tf_color=pwm_binding_site_color, 
                                  output_svg=output_image_as_svg, 
                                  plot_resolution=plot_resolution, 
                                  zoom_range=zoom_range,
                                  output_name=output_name)

if __name__ == "__main__":
   main(sys.argv[1:])

