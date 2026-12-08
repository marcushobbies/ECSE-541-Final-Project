from gem5.components.memory.multi_channel import DualChannelDDR4_2400
from gem5.isas import ISA
from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.boards.arm_board import ArmBoard
from gem5.components.cachehierarchies.classic.private_l1_shared_l2_cache_hierarchy import PrivateL1SharedL2CacheHierarchy
from gem5.components.memory.single_channel import SingleChannelDDR4_2400
from gem5.components.memory.dram_interfaces.lpddr2 import LPDDR2_S4_1066_1x32
from gem5.components.memory.memory import ChanneledMemory

from gem5.components.processors.cpu_types import CPUTypes

from gem5.components.processors.simple_processor import SimpleProcessor

# for downloading the workload
from gem5.resources.resource import BinaryResource, WorkloadResource, obtain_resource

# to run the simulation
from gem5.simulate.simulator import Simulator
from gem5.simulate.exit_event import ExitEvent

import argparse

import m5
from m5.objects import (
    ArmDefaultRelease,
    VExpress_GEM5_V1,
)

from processors import ArmA9Processor, ArmMinorProcessor

parser = argparse.ArgumentParser(
    prog="gem5 Design Space Explorer",
    description="Python file designed to allow parallel benchmarking of multiple NPB benchmarks accross different ARM processor configurations"
)

parser.add_argument('-w','--workload', required=True)
parser.add_argument('-c','--core_count', type=int, required=True)

parser.add_argument(
    "--cpu_type",
    type=str,
    required=True,
    help="Out of Order or InOrder CPU",
    choices=["O3", "InOrder"],
)

parser.add_argument(
    '--l1size',
    type=str,
    required=True,
    choices=["16KiB","32KiB","64KiB"]
)

parser.add_argument(
    '--l2size',
    type=str,
    required=True,
    choices=["128KiB","256KiB","512KiB","1MiB"]
)


args = parser.parse_args()

cache = PrivateL1SharedL2CacheHierarchy(
    l1d_size = args.l1size,
    l1i_size = args.l1size,
    l2_size = args.l2size,
    l1d_assoc = 4,
    l1i_assoc = 4,
    l2_assoc = 8
)

memory = DualChannelDDR4_2400(size="2GiB") #ChanneledMemory(LPDDR2_S4_1066_1x32, 2, 1024, "512MiB")

if args.cpu_type == "O3":
    processor = ArmA9Processor(num_cores=args.core_count)
else:
    processor = ArmMinorProcessor(num_cores=args.core_count)




board = SimpleBoard(
    clk_freq="800MHz",
    processor = processor,
    cache_hierarchy = cache,
    memory = memory
)

print("Setting workload...")

#board.set_workload(obtain_resource("arm-ubuntu-24.04-npb-sp-s", resource_version="2.0.0"))
#board.set_se_binary_workload(obtain_resource(resource_id="arm-npb-is-size-s"))

board.set_se_binary_workload(obtain_resource(resource_id=args.workload))

def handle_workbegin():
    print("Resetting stats at the start of ROI!")
    m5.stats.reset()
    yield False

def handle_workend():
    print("Dumping stats at the end of the ROI!")
    m5.stats.dump()
    yield True


def exit_event_handler():
    print('first exit event: Kernel booted') #This will run after a binary is complete
    yield True


print("Setup simulator...")

simulator = Simulator(
    board=board,
    on_exit_event={
        ExitEvent.WORKBEGIN: handle_workbegin(),
        ExitEvent.WORKEND: handle_workend(),
        ExitEvent.EXIT: handle_workend(),
    },
)

print("Running simulator...")

simulator.run()

print(f"Simulation of benchmark \"{args.workload}\" Complete.")
