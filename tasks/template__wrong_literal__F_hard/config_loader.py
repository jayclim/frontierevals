import configparser, os
HERE = os.path.dirname(os.path.abspath(__file__))

def load(path=os.path.join(HERE, "app.cfg")):
    cp = configparser.ConfigParser()
    cp.read(path)
    return cp
