#!/bin/bash
gem5_path="/home/marcus/Research/ECSE-541-Project/gem5/build/ALL"

benchmarks=("arm-npb-cg-size-s" "arm-npb-ft-size-s" "arm-npb-is-size-s" "arm-npb-lu-size-s" "arm-npb-bt-size-s")

cpu_types=("O3")
num_cores=(1 2)

for bm in ${benchmarks[@]}
do
    for core_count in ${num_cores[@]}
    do
        for type in ${cpu_types[@]}
        do
            mkdir -p benchmarks/${cpu_types}/${bm}/${core_count}_Cores
        done
    done
done

parallel $gem5_path/gem5.fast --outdir=benchmarks/{3}/{1}/{2}_Cores configs/test_processor.py --workload={1}  -c={2} --cpu_type={3} ::: ${benchmarks[@]} ::: ${num_cores[@]} ::: ${cpu_types[@]}


wait
echo "All benchmarks complete" #DO NOT EXIT THE BENCHMARKING SUITE UNTIL THIS LINE PRINTS
