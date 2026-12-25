class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        m = min(n, 3)
        buttons = (0b111, 0b010, 0b101, 0b001)
        bulb_mask = (1 << m) - 1
        initial = bulb_mask
        states = set()

        for mask in range(16):
            k = mask.bit_count()
            if k > presses or (presses - k) % 2 != 0:
                continue

            state = initial
            for i, b in enumerate(buttons):
                if (mask >> i) & 1:
                    state ^= b
            states.add(state & bulb_mask)

        return len(states)
