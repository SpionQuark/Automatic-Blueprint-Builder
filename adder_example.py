#   Not yet functional
# 
#   Do not use this script
#   as it is not yet finished.

from quart import Quart

# Importing the adder
from manager.blueprintadder import BlueprintAdder

app = Quart(__name__)

# Creating a new instance of the BlueprintAdder
bpa = BlueprintAdder()

# Host the app

# if __name__ == "__main__":
#     app.run("localhost", 65535)