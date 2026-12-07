#!/bin/bash
gem5_path="/home/marcus/Research/ECSE-541-Project/gem5/build/ALL"

benchmarks=("bt")
benchmark_size="s"

cpu_types=("InOrder")
num_cores=(1 2)

for bm in ${benchmarks[@]}
do
    for core_count in ${num_cores[@]}
    do
        for type in ${cpu_types[@]}
        do
            mkdir -p benchmarks/${cpu_types}_cores/${bm}-${benchmark_size}--${core_count}
        done
    done
done

parallel $gem5_path/gem5.opt --outdir=benchmarks/{3}_cores/{1}-${benchmark_size}--{2} configs/test_processor_npb.py --benchmark={1} --size=$benchmark_size -c={2} --cpu_type={3} ::: ${benchmarks[@]} ::: ${num_cores[@]} ::: ${cpu_types[@]}

wait
echo "All benchmarks complete" #DO NOT EXIT THE BENCHMARKING SUITE UNTIL THIS LINE PRINTS
