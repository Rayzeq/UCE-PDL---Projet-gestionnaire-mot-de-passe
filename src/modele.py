from model import actions
from model import settings
from model import generator
from model import storage


class Modele():
    def __init__(self):
        self.actions = actions
        self.generator = generator
        self.settings = settings
        self.storage = storage
