from src.Engine.Core.Engine import Engine
from src.Games.TestGame.OverlockArena import OverlockArena

game = OverlockArena("Overlock Arena")
engine = Engine(1280, 720, "Brick Games")
game.add_engine(engine)
engine.inity_game(game)

game_has_init = False

while engine.isRunning:
    engine.process_event()
    engine.update()
    engine.draw()
    engine.calculate_delta_time()

    if not game_has_init:
        game.inity_game()
        game_has_init = True

engine.close()
