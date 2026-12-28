class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        res = [0] * (n + 1)

        for first, last, seats in bookings:
            res[first - 1] += seats
            res[last] -= seats

        for i in range(1, n):
            res[i] += res[i - 1]

        return res[:n]
