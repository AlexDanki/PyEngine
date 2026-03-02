from pygame.math import Vector2

# Checa colisão entre duas esferas lógicas
def check_spheres_collision(pos1, pos2, rad1, rad2):
    dist = Vector2(pos1 - pos2).magnitude()
    tolerance_distance = rad1 + rad2

    if dist <= tolerance_distance:
        return True

    return False

def resolve_sphere_collisions_same_group(group, entity):
    for enemy in group:
        if enemy != entity:
            collision = check_spheres_collision(entity.gameObject.pos, enemy.gameObject.pos, 30, 30)
            if collision:
                diff = entity.gameObject.pos - enemy.gameObject.pos
                dist = diff.length()
                overlap = (30 + 30) - dist
                if overlap > 0:
                    correction = diff.normalize() * (overlap / 2)
                    entity.gameObject.pos += correction
                    enemy.gameObject.pos -= correction


