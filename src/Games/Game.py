from abc import ABC, abstractmethod

class Game(ABC):
    def __init__(self, _name):
        self.name = _name
        self.engine = None
        self.all_entities = []

    def update(self):
        for entity in self.all_entities:
            if entity.sprite.alive() == False:
                self.all_entities.remove(entity)

        for entity in self.all_entities:
            entity.update()

    @abstractmethod
    def draw(self):
        pass

    def add_engine(self, _engine):
        self.engine = _engine

    def add_entity(self, entity):
        self.engine.add_entities(entity)
        self.all_entities.append(entity)