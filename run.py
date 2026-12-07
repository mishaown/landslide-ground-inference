"""Run ground-observation inference experiments with external inputs and outputs."""
from pathlib import Path
import argparse,os,subprocess,sys
REPO=Path(__file__).resolve().parent
SITES=('minor-creek','johnson-creek','two-towers','all')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['verify','prepare-data','reproduce','figures','check-results'])
    p.add_argument('--site',choices=SITES,default='all')
    p.add_argument('--stage',default='all')
    p.add_argument('--data-root',type=Path,default=REPO/'data')
    p.add_argument('--output-root',type=Path,required=True)
    p.add_argument('--results-root',type=Path)
    p.add_argument('--with-source',action='store_true',help='Also compare against the separately acquired Minor Creek simulator.')
    args=p.parse_args();out=args.output_root.expanduser().resolve()
    if out==REPO or out.is_relative_to(REPO):p.error('Choose an output directory outside this repository.')
    if not (REPO/'scripts/verify_coordinates.py').exists():
        p.error('The implementation is distributed in the local peer-testing package until acceptance; see README.md.')
    out.mkdir(parents=True,exist_ok=True)
    env=os.environ.copy();env.update(LANDSLIDE_OUTPUT_ROOT=str(out),LANDSLIDE_DATA_ROOT=str(args.data_root.expanduser().resolve()),
        LANDSLIDE_RESULTS_ROOT=str((args.results_root or out).expanduser().resolve()),MPLBACKEND='Agg',
        PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    def call(name,*extra):
        command=[sys.executable,'-B',str(REPO/'scripts'/name),*extra]
        log=out/(Path(name).stem+('_'+extra[0] if extra else '')+'.log')
        print('Running',name,*extra,flush=True)
        with log.open('w',encoding='utf-8') as f:
            result=subprocess.run(command,cwd=REPO,env=env,stdout=f,stderr=subprocess.STDOUT)
        if result.returncode:
            print(log.read_text(encoding='utf-8'),file=sys.stderr);raise SystemExit(result.returncode)
    if args.command=='verify':
        call('law_equivalence.py');call('check_mechanical_jacobians.py');call('verify_coordinates.py')
        if args.with_source:call('verify_study.py')
    elif args.command=='prepare-data':
        if args.site not in ('johnson-creek','all'):p.error('prepare-data builds Johnson Creek daily CSVs; the other readers use original inputs directly.')
        call('prepare_johnson_data.py')
    elif args.command=='check-results':
        if args.site not in ('all',):p.error('check-results checks the combined Minor Creek/Johnson Creek outputs; mapping checks for all three sites are also in verify.')
        call('check_reference_results.py')
    elif args.command=='figures':
        if args.site in ('minor-creek','all'):
            call('draw_interpretation.py');call('draw_minor_creek.py')
            call('draw_pressure_profile.py','--destination',str(out/'figures'))
        if args.site in ('johnson-creek','all'):call('draw_johnson_creek.py')
        if args.site in ('two-towers','all'):call('two_towers.py','figures')
    else:
        minor={'verify':'verify_study.py','full-reduced':'compare_minor_creek_full_reduced.py',
            'creep-synthetic':'run_creep_synthetic.py','bounds':'run_bounds.py','penalty':'run_penalty.py',
            'residuals':'run_residuals.py','export':'export_tables.py'}
        selected=SITES[:-1] if args.site=='all' else [args.site]
        for site in selected:
            if site=='minor-creek':
                stages=list(minor) if args.stage=='all' else [args.stage]
                for stage in stages:
                    if stage not in minor:p.error('Unknown Minor Creek stage: '+stage)
                    call(minor[stage])
            elif site=='johnson-creek':
                if args.stage=='fitted-exponent':
                    for stage in ['prepare','pilot','fit']:call('johnson_fitted_exponent.py',stage)
                    call('johnson_boundary_recovery.py');continue
                stages=['prepare','fit','freeze','evaluate','sensitivity'] if args.stage=='all' else [args.stage]
                if ('prepare' in stages
                    and not (out/'prepared_data/johnson_creek/development_daily.csv').exists()
                    and not (args.data_root/'johnson_creek/development_daily.csv').exists()):
                    call('prepare_johnson_data.py')
                for stage in stages:
                    if stage not in ['prepare','fit','freeze','evaluate','sensitivity']:p.error('Unknown Johnson Creek stage: '+stage)
                    call('johnson_creek.py',stage)
            else:
                stages=['prepare','fit','freeze','evaluate','extension'] if args.stage=='all' else [args.stage]
                for stage in stages:
                    if stage=='extension':call('two_towers_extension.py')
                    elif stage in ['prepare','fit','freeze','evaluate']:call('two_towers.py',stage)
                    else:p.error('Unknown Two Towers stage: '+stage)
    print('Outputs:',out,flush=True)
if __name__=='__main__':main()
