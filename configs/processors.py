from gem5.isas import ISA
from gem5.components.processors.base_cpu_core import BaseCPUCore
from gem5.components.processors.base_cpu_processor import BaseCPUProcessor

from m5.objects.ArmCPU import ArmMinorCPU, ArmO3CPU
from m5.objects.FuncUnitConfig import *

class ArmA9O3(ArmO3CPU):
    def __init__(self):
        super().__init__()
        self.fetchWidth = 2
        self.decodeWidth = 2
        self.renameWidth = 2
        self.dispatchWidth = 2
        self.issueWidth = 2
        self.wbWidth = 2
        self.commitWidth = 2

        self.numROBEntries = 40
        self.numPhysIntRegs = 62
        self.numPhysFloatRegs = 256

        

class ArmA9Core(BaseCPUCore):
    def __init__(self):
        core = ArmA9O3();
        super().__init__(core, ISA.ARM)

class ArmA9Processor(BaseCPUProcessor):
    def __init__(self, num_cores: int):
        super().__init__(
            clk_freq="2GHz",
            cores = [
                ArmA9Core()
                for i in range(num_cores)
            ]
        )
        

class ArmMinor2Wide(ArmMinorCPU):
    def __init__(self):
        super().__init__()
        self.decodeInputWidth = 2
        self.executeInputWidth = 2
        self.executeIssueLimit = 2
        self.executeCommitLimit = 2


class ArmMinorCore(BaseCPUCore):
    def __init__(self):
        core = ArmMinor2Wide()
        super().__init__(core, ISA.ARM)


class ArmMinorProcessor(BaseCPUProcessor):
    def __init__(self, num_cores: int):
        super().__init__(
            clk_freq="2GHz",
            cores=[
                ArmMinorCore()
                for _ in range(num_cores)
            ]
        )
