#!/bin/bash
gem5_path="/home/marcus/Research/ECSE-541-Project/gem5/build/ALL"

benchmarks=("arm-npb-cg-size-s" "arm-npb-ft-size-s" "arm-npb-is-size-s" "arm-npb-lu-size-s" "arm-npb-bt-size-s")
num_cores=(1)


cpu_types=("O3" "InOrder")

l1size=("16KiB" "32KiB" "64KiB")
l2size=("128KiB" "256KiB" "512KiB" "1MiB")

for bm in ${benchmarks[@]}
do
    for core_count in ${num_cores[@]}
    do
        for type in ${cpu_types[@]}
        do
            for l1 in ${l1size[@]}
            do
                for l2 in ${l1size[@]}
                do
                    mkdir -p benchmarks/${cpu_types}/${bm}/${core_count}_Cores/Cache/${l1}_L1_${l2}_L2
                done
            done
        done
    done
done

parallel $gem5_path/gem5.fast --outdir=benchmarks/{3}/{1}/{2}_Cores/Cache/{4}_L1_{5}_L2/ configs/test_processor.py --workload={1}  -c={2} --cpu_type={3} --l1size={4} --l2size={5} ::: ${benchmarks[@]} ::: ${num_cores[@]} ::: ${cpu_types[@]} ::: ${l1size[@]} ::: ${l2size[@]}


wait
echo "All benchmarks complete" #DO NOT EXIT THE BENCHMARKING SUITE UNTIL THIS LINE PRINTS
