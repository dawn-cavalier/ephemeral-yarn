import re
import pygame

BASE_PATH = "wave_function_collapse"


def main():
    pygame.init()

    tile_set = process_tile_set()
    run_game_loop(tile_set[0])

    pygame.quit()


def process_tile_set() -> tuple[pygame.Surface]:
    _get_tile_set_info("spritesheet/spritesheetInfo.txt")
    raw_tile_set = pygame.image.load(
        f"{BASE_PATH}/spritesheet/roguelikeSheet_transparent.png"
    )

    return (raw_tile_set,)


def _get_tile_set_info(path: str) -> tuple[tuple[int, int], int]:
    with open(f"{BASE_PATH}/{path}", "r") as file:
        content = file.read()

    tile_size = re.match(r"TILE SIZE:\t* *([0-9]+) *x *([0-9]+)", content)
    if tile_size is None:
        raise LookupError("Info file missing Tile Size")
    tile_size = (int(tile_size.group(1)), int(tile_size.group(2)))

    margin = re.match(r"MARGIN:\t* *([0-9]+)", content)
    if margin is None:
        raise LookupError("Info file missing Margin Size")
    margin = int(margin.group(1))

    return (tile_size, margin)


def run_game_loop(tile_set: pygame.Surface):
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("black")

        # RENDER YOUR GAME HERE
        screen.blit(tile_set)

        # flip() the display to put your work on screen
        pygame.display.flip()
        clock.tick(60)  # limits FPS to 60


if __name__ == "__main__":
    main()
