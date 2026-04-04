from quart import Quart
from manager.blueprintmanager import BlueprintManager

app = Quart(__name__)

BlueprintManager(app)

@app.route("/")
async def home():
    return "Hello World"

if __name__ == "__main__":
    app.run()