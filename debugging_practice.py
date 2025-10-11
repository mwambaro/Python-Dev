import pdb
import logging

class Debugger:
    def crash(self, first=10, second=0):
        try:
            quotient = first/second
            print(f"This line may never run. Quotient: {quotient}")
        except Exception as e:
            pdb.set_trace()
            logging.basicConfig(level=logging.DEBUG)
            logging.debug("App crashed. Exception: {}".format(e))

debugger = Debugger()
debugger.crash()