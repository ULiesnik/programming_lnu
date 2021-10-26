import random
import functions as f
import validation as v
import iterator as it
import LinkedList as L
from abc import ABC, abstractmethod

class Strategy(ABC):
    @abstractmethod
    def do_algorithm(self,data):
        pass

class Strategy1(Strategy):
    def __init__(self):
        pass

    def do_algorithm(self,data):
        f.insert(data)

class Strategy2(Strategy):
    def __init__(self):
        pass

    def do_algorithm(self,data):
        f.insert2(data)

class Context:
    def __init__(self,strategy):
        self._strategy=strategy

    def strategy_set(self,strategy):
        self._strategy=strategy

    def use_strategy(self,data):
        self._strategy.do_algorithm(data)




