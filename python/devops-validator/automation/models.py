from typing import TypedDict


class CommandResult(TypedDict):
    success:bool
    output:str
    error:str
    returncode: int | None

class SummaryResult(TypedDict):
    total:int
    passed:int
    failed:int
    success_rate:float