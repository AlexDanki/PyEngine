from abc import ABC, abstractmethod
from src.Engine.Physics.Physics import resolve_sphere_collisions_same_group
from src.Engine.Physics.PhysicsEngine import PhysicsEngine
class Game(ABC):
    def __init__(self, _name):
        self.name = _name
        self.engine = None
        self.all_entities = []
        self.physics = PhysicsEngine()


    def update(self):
        self.physics.step(self.engine.deltaTime)
        for entity in self.all_entities:
            if entity.sprite.alive() == False:
                self.all_entities.remove(entity)

        for entity in self.all_entities:
            entity.update()

    def draw(self):
        self.drawGizmos()

    def add_engine(self, _engine):
        self.engine = _engine

    def add_entity(self, entity):
        self.engine.add_entities(entity)
        self.all_entities.append(entity)

    def drawGizmos(self):
        for entity in self.all_entities:
            entity.gizmos_circle()

    def resolve_collision_same_group(self, group):
        for entity in group:
            resolve_sphere_collisions_same_group(group, entity)