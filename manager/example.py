from quart import Quart

from manager.blueprintmanager import BlueprintManager

app = Quart(__name__)

bpm = BlueprintManager(debugging=True)

bpm.activate_blueprints(app)

if __name__ == "__main__":
    app.run("localhost", 65535)