"""Write at least two focused tests before submitting Lab 02."""

import unittest

from star_sprout_lab import InputState, initial_state, step , World


class StudentLab02Tests(unittest.TestCase):
    def test_replace_with_a_specific_movement_or_boundary_case(self) -> None:
        before = initial_state(seed=42)
        after = step(before, InputState(right=True), 0.01)
        self.assertGreater(after.player.x, before.player.x)

    def test_precision_mode_reduces_speed(self):
        """測試：精準模式下的位移量是否真的比較少 (測試精準速度)"""
        # 建立兩個世界，一個正常移動，一個精準移動
        world_normal = World.create()
        world_precise = World.create()
        
        # 兩者都給予向右移動與相同的 dt
        world_normal.step(InputState(right=True), 0.05)
        world_precise.step(InputState(right=True, precision=True), 0.05)
        
        # 正常世界的 x 座標應該要大於精準世界的 x 座標
        self.assertTrue(world_normal.player.x > world_precise.player.x)

    def test_player_cannot_move_past_right_boundary(self):
        """測試：玩家一直往右走，是否會被限制在右邊界 (測試邊界)"""
        world = World.create()
        
        # 給予一個極大的時間 (會被系統 cap 住) 並連續跑幾次，確保撞到牆壁
        for _ in range(100):
            world.step(InputState(right=True), 0.05)
            
        expected_max_x = world.config.width - world.player.radius
        self.assertEqual(world.player.x, expected_max_x)


if __name__ == "__main__":
    unittest.main()
