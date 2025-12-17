from flask import Blueprint, render_template, current_app
import json


bp = Blueprint(
    'public',
    __name__,
)


@bp.get("/")
def index():
    """
    page d'accueil

    :returns: template
    """
    print("connexion SOFAIR index")

    statJsonST = {
        "nb_instances": 0,
        "nb_things": 0,
        "nb_observedProperties": 0,
        "nb_observations": 0,
    }

    # print(current_app.config)
    with open(
        current_app.config['STATIC_PATH'] / "json" / "STAInstances.json", encoding="utf-8"
    ) as json_src:
        baseJsonST = json.load(json_src)

    baseJsonST = baseJsonST["instances"]
    statJsonST["nb_instances"] = len(baseJsonST)

    for i in baseJsonST:
        statJsonST["nb_things"] += i["nb_things"]
        statJsonST["nb_observedProperties"] += i["nb_observedProperties"]
        statJsonST["nb_observations"] += i["nb_observations"]

    return render_template(
        "home.html",
        baseJsonST=baseJsonST,
        statJsonST=statJsonST,
    )


@bp.get("/create-instance")
def createinstance():
    """
    Fiche sta

    :returns: template
    """
    print("Page create-instance")
    with open(
        current_app.config['STATIC_PATH'] / "json" / "STAServices.json", encoding="utf-8"
    ) as json_src:
        baseAPIServices = json.load(json_src)
    baseAPIServices = baseAPIServices["STAServices"]

    return render_template("create-instance.html", baseAPIServices=baseAPIServices)
