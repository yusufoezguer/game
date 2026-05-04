def collision_check_player(self, player):
    if self.rect.colliderect(player):

        if player.velocity_y > 0 and player.rect.bottom >= self.rect.top:
            if player.rect.centerx < self.rect.centerx or player.rect.centerx > self.rect.centerx:
                player.jump_count = 0
                player.jump()
                print("Jumped on opponent")

        # seitliche collision
        elif self.rect.right > player.rect.left and self.rect.left < player.rect.right and self.rect.top < player.rect.bottom:
            if self.rect.centerx < player.rect.centerx:
                # Opponent is on the left, push player right
                overlap = self.rect.right - player.rect.left
                player.rect.x += overlap
            else:
                overlap = player.rect.right - self.rect.left
                player.rect.x -= overlap


        elif self.rect.right > player.rect.left and self.rect.left < player.rect.right and self.rect.top < player.rect.bottom:
            if self.rect.centerx < player.rect.centerx:
                overlap = self.rect.right - player.rect.left
                player.rect.x += overlap
            else:
                overlap = player.rect.right - self.rect.left
                player.rect.x -= overlap
