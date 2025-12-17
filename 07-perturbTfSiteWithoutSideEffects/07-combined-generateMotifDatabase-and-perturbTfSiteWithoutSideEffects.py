import sys
import subprocess
import os
import shlex
import logging

def parse_args(argv):
    # Arguments for 07-perturbTfSiteWithoutSideEffects.py
    main_args = {
        'sequence_to_annotate': '',
        'primary_tf_name': '',
        'primary_affinity_reference_data': '',
        'primary_core_binding_site_definition': '',
        'primary_pwm_data': '',
        'primary_pwm_minimum_score': '',
        'primary_snv_effects_to_report': '',
        'primary_optimization_threshold': '',
        'primary_suboptimization_threshold': '',
        'secondary_affinity_information': '',
        'secondary_affinity_files': '',
        'secondary_pwm_input': '',
        'secondary_pwm_minimum_score': '',
        'secondary_minimum_binding_change': '',
        'outdir': ''
    }
    # Motif params for primary PWM
    motif_primary = {
        'motif_input_file': '',
        'motif_input_format': '',
        'motif_filter_keywords': '',
        'motif_use_pseudocounts': '',
        'motif_background_frequencies': '',
        'motif_output_name': ''
    }
    # Motif params for secondary PWM
    motif_secondary = {
        'motif_input_file2': '',
        'motif_input_format2': '',
        'motif_filter_keywords2': '',
        'motif_use_pseudocounts2': '',
        'motif_background_frequencies2': '',
        'motif_output_name2': ''
    }
    # Parse argv
    i = 0
    while i < len(argv):
        arg = argv[i]
        # Main script args
        if arg in ('-s', '--sequence_to_annotate'):
            main_args['sequence_to_annotate'] = argv[i+1]; i += 2
        elif arg in ('-n', '--primary_tf_name'):
            main_args['primary_tf_name'] = argv[i+1]; i += 2
        elif arg in ('-a', '--primary_affinity_reference_data'):
            main_args['primary_affinity_reference_data'] = argv[i+1]; i += 2
        elif arg in ('-c', '--primary_core_binding_site_definition'):
            main_args['primary_core_binding_site_definition'] = argv[i+1]; i += 2
        elif arg in ('-p', '--primary_pwm_data'):
            main_args['primary_pwm_data'] = argv[i+1]; i += 2
        elif arg in ('-m', '--primary_pwm_minimum_score'):
            main_args['primary_pwm_minimum_score'] = argv[i+1]; i += 2
        elif arg in ('-e', '--primary_snv_effects_to_report'):
            main_args['primary_snv_effects_to_report'] = argv[i+1]; i += 2
        elif arg in ('-o', '--primary_optimization_threshold'):
            main_args['primary_optimization_threshold'] = argv[i+1]; i += 2
        elif arg in ('-b', '--primary_suboptimization_threshold'):
            main_args['primary_suboptimization_threshold'] = argv[i+1]; i += 2
        elif arg in ('-A', '--secondary_affinity_information'):
            main_args['secondary_affinity_information'] = argv[i+1]; i += 2
        elif arg in ('-F', '--secondary_affinity_files'):
            main_args['secondary_affinity_files'] = argv[i+1]; i += 2
        elif arg in ('-P', '--secondary_pwm_input'):
            main_args['secondary_pwm_input'] = argv[i+1]; i += 2
        elif arg in ('-M', '--secondary_pwm_minimum_score'):
            main_args['secondary_pwm_minimum_score'] = argv[i+1]; i += 2
        elif arg in ('-B', '--secondary_minimum_binding_change'):
            main_args['secondary_minimum_binding_change'] = argv[i+1]; i += 2
        elif arg in ('-d', '--outdir'):
            main_args['outdir'] = argv[i+1]; i += 2
        # Motif params for primary
        elif arg == '--motif_input_file':
            motif_primary['motif_input_file'] = argv[i+1]; i += 2
        elif arg == '--motif_input_format':
            motif_primary['motif_input_format'] = argv[i+1]; i += 2
        elif arg == '--motif_filter_keywords':
            motif_primary['motif_filter_keywords'] = argv[i+1]; i += 2
        elif arg == '--motif_use_pseudocounts':
            motif_primary['motif_use_pseudocounts'] = argv[i+1]; i += 2
        elif arg == '--motif_background_frequencies':
            motif_primary['motif_background_frequencies'] = argv[i+1]; i += 2
        elif arg == '--motif_output_name':
            motif_primary['motif_output_name'] = argv[i+1]; i += 2
        # Motif params for secondary
        elif arg == '--motif_input_file2':
            motif_secondary['motif_input_file2'] = argv[i+1]; i += 2
        elif arg == '--motif_input_format2':
            motif_secondary['motif_input_format2'] = argv[i+1]; i += 2
        elif arg == '--motif_filter_keywords2':
            motif_secondary['motif_filter_keywords2'] = argv[i+1]; i += 2
        elif arg == '--motif_use_pseudocounts2':
            motif_secondary['motif_use_pseudocounts2'] = argv[i+1]; i += 2
        elif arg == '--motif_background_frequencies2':
            motif_secondary['motif_background_frequencies2'] = argv[i+1]; i += 2
        elif arg == '--motif_output_name2':
            motif_secondary['motif_output_name2'] = argv[i+1]; i += 2
        else:
            i += 1
    return main_args, motif_primary, motif_secondary

def run_generateMotifDatabase(motif_args, output_name):
    cmd = [sys.executable, os.path.join(os.path.dirname(__file__), '../02-generateMotifDatabase/02-generateMotifDatabase.py')]
    if motif_args['motif_input_file']: cmd += ['-i', motif_args['motif_input_file']]
    if motif_args['motif_input_format']: cmd += ['-f', motif_args['motif_input_format']]
    if motif_args['motif_filter_keywords']: cmd += ['-k', motif_args['motif_filter_keywords']]
    if motif_args['motif_use_pseudocounts']: cmd += ['-p', motif_args['motif_use_pseudocounts']]
    if motif_args['motif_background_frequencies']: cmd += ['-b', motif_args['motif_background_frequencies']]
    cmd += ['-o', output_name]
    subprocess.check_call(cmd)
    return output_name

def main():
    main_args, motif_primary, motif_secondary = parse_args(sys.argv[1:])
    cwd = os.getcwd()
    # Generate PWM for primary if motif input file is provided
    if motif_primary['motif_input_file']:
        output_name = motif_primary['motif_output_name'] or 'primary_pwm_generated.tsv'
        # If output_name is an absolute path, use it directly; otherwise, prepend cwd
        #logging.error("-----------1a " + output_name)
        output_path = output_name
        #if os.path.isabs(output_name):
        #    output_path = output_name
        #else:
        #    output_path = os.path.join(cwd, output_name)

        #logging.error("-----------1b " + output_path)

        # Always create parent directory of output_path
        parent_dir = os.path.dirname(output_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        run_generateMotifDatabase(motif_primary, output_path)
        main_args['primary_pwm_data'] = output_path
    # Generate PWM for secondary if motif input file is provided
    if motif_secondary['motif_input_file2']:
        output_name2 = motif_secondary['motif_output_name2'] or 'secondary_pwm_generated.tsv'
        #logging.error("-----------2A " + output_name2)
        output_path2 = output_name2
        #if os.path.isabs(output_name2):
        #    output_path2 = output_name2
        #else:
        #    output_path2 = os.path.join(cwd, output_name2)

        #logging.error("-----------2b" + output_path)

        parent_dir2 = os.path.dirname(output_path2)
        if parent_dir2:
            os.makedirs(parent_dir2, exist_ok=True)
        run_generateMotifDatabase({
            'motif_input_file': motif_secondary['motif_input_file2'],
            'motif_input_format': motif_secondary['motif_input_format2'],
            'motif_filter_keywords': motif_secondary['motif_filter_keywords2'],
            'motif_use_pseudocounts': motif_secondary['motif_use_pseudocounts2'],
            'motif_background_frequencies': motif_secondary['motif_background_frequencies2'],
            'motif_output_name': motif_secondary['motif_output_name2']
        }, output_path2)
        main_args['secondary_pwm_input'] = output_path2
    # Build command for 07-perturbTfSiteWithoutSideEffects.py
    cmd = [sys.executable, os.path.join(os.path.dirname(__file__), '07-perturbTfSiteWithoutSideEffects.py')]
    if main_args['sequence_to_annotate']: cmd += ['-s', main_args['sequence_to_annotate']]
    if main_args['primary_tf_name']: cmd += ['-n', main_args['primary_tf_name']]
    if main_args['primary_affinity_reference_data']: cmd += ['-a', main_args['primary_affinity_reference_data']]
    if main_args['primary_core_binding_site_definition']: cmd += ['-c', main_args['primary_core_binding_site_definition']]
    if main_args['primary_pwm_data']: cmd += ['-p', main_args['primary_pwm_data']]
    if main_args['primary_pwm_minimum_score']: cmd += ['-m', main_args['primary_pwm_minimum_score']]
    if main_args['primary_snv_effects_to_report']: cmd += ['-e', main_args['primary_snv_effects_to_report']]
    if main_args['primary_optimization_threshold']: cmd += ['-o', main_args['primary_optimization_threshold']]
    if main_args['primary_suboptimization_threshold']: cmd += ['-b', main_args['primary_suboptimization_threshold']]
    if main_args['secondary_affinity_information']: cmd += ['-A', main_args['secondary_affinity_information']]
    if main_args['secondary_affinity_files']: cmd += ['-F', main_args['secondary_affinity_files']]
    if main_args['secondary_pwm_input']: cmd += ['-P', main_args['secondary_pwm_input']]
    if main_args['secondary_pwm_minimum_score']: cmd += ['-M', main_args['secondary_pwm_minimum_score']]
    if main_args['secondary_minimum_binding_change']: cmd += ['-B', main_args['secondary_minimum_binding_change']]
    if main_args['outdir']: cmd += ['-d', main_args['outdir']]
    subprocess.check_call(cmd)

if __name__ == '__main__':
    main()
