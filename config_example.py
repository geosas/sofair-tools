from pathlib import Path


basedir = Path(__file__).resolve().parent

class Config:
    
    #####################################
    # flask config
    #####################################

    URL_PROJET = "https://geosas.fr/sofair-test/"
    APP_TITLE = "SOFAIR tools"
    
    GITHUB_PROJET = "geosas/sofair-tools"
    #####################################
    #  sofair config
    #####################################

    DATA_PATH = basedir / "data"
    STATIC_PATH = basedir / "static"

    #####################################
    #  authentification config
    #####################################
    AUTH_MODE = "georchestra"

    #####################################
    #  georchestra config
    #####################################
    PAGE_NAME = "sofair-tools"