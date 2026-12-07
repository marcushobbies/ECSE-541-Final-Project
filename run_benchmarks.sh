#!/bin/bash
gem5_path="/home/marcus/Research/ECSE-541-Project/gem5/build/ALL/"

benchmarks=("arm-npb-cg-size-s" "arm-npb-ft-size-s" "arm-npb-is-size-s" "arm-npb-lu-size-s" "arm-npb-bt-size-s")

num_cores=1

for binary in ${benchmarks[@]}
do
    mkdir -p benchmarks/$binary
    echo Running benchmark with binary "$binary", core_count=$num_cores
    $gem5_path/gem5.opt --outdir="benchmarks/$binary" configs/test_processor.py --workload="$binary" -c=$num_cores &
done

wait
echo "All benchmarks complete" #DO NOT EXIT THE BENCHMARKING SUITE UNTIL THIS LINE PRINTS
